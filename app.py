from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import json
import io
import os
from PIL import Image
import pytesseract
from dotenv import load_dotenv
from openai import OpenAI
from skillmap_options import SKILLMAP_OPTIONS

load_dotenv()

app = Flask(__name__)
CORS(app)  # フロントエンドからのリクエストを許可
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

# Windowsなどでtesseractのパスが必要な場合は環境変数で指定
tesseract_cmd = os.getenv('TESSERACT_CMD')
if tesseract_cmd:
    pytesseract.pytesseract.tesseract_cmd = tesseract_cmd

@app.route('/api/generate-skillmap', methods=['POST'])
def generate_skillmap():
    """
    .skillmap ファイルを生成するAPI
    リクエストボディのJSONデータをそのまま返却し、ファイルダウンロード用のヘッダーを設定
    """
    try:
        # リクエストボディからJSONデータを取得
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'JSONデータが提供されていません'}), 400
        
        # JSONデータを文字列に変換
        json_string = json.dumps(data, ensure_ascii=False, indent=2)
        
        # メモリ上でファイルを作成
        file_buffer = io.BytesIO()
        file_buffer.write(json_string.encode('utf-8'))
        file_buffer.seek(0)
        
        # レスポンスを作成（ファイルダウンロード用のヘッダーを設定）
        response = send_file(
            file_buffer,
            as_attachment=True,
            download_name='skill.skillmap',
            mimetype='application/json'
        )
        
        return response
        
    except Exception as e:
        return jsonify({'error': f'ファイル生成中にエラーが発生しました: {str(e)}'}), 500

@app.route('/api/parse-skillmap', methods=['POST'])
def parse_skillmap():
    """
    .skillmap ファイルを解析するAPI
    multipart/form-dataでアップロードされたファイルをJSONとしてパース
    """
    try:
        # アップロードされたファイルを取得
        if 'file' not in request.files:
            return jsonify({'error': 'ファイルが提供されていません'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'ファイルが選択されていません'}), 400
        
        # ファイルの拡張子をチェック
        if not file.filename.endswith('.skillmap'):
            return jsonify({'error': '.skillmapファイルをアップロードしてください'}), 400
        
        # ファイル内容を読み取り
        file_content = file.read().decode('utf-8')
        
        # JSONとしてパース
        try:
            parsed_data = json.loads(file_content)
        except json.JSONDecodeError as e:
            return jsonify({'error': f'JSONの解析に失敗しました: {str(e)}'}), 400
        
        # パースされたデータを返却
        return jsonify(parsed_data)
        
    except Exception as e:
        return jsonify({'error': f'ファイル解析中にエラーが発生しました: {str(e)}'}), 500

@app.route('/health', methods=['GET'])
def health_check():
    """ヘルスチェック用エンドポイント"""
    return jsonify({'status': 'OK', 'message': 'サーバーは正常に動作しています'})

@app.route('/api/ocr-code-from-image', methods=['POST'])
def ocr_code_from_image():
    """画像からコードテキストを抽出して返す"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': '画像ファイルが提供されていません'}), 400

        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'ファイルが選択されていません'}), 400

        image = Image.open(file.stream)
        # 言語は英数字中心を想定。必要に応じてtesseractの言語データを増やす
        code_text = pytesseract.image_to_string(image)

        return jsonify({ 'code_text': code_text })
    except Exception as e:
        return jsonify({'error': f'OCR処理中にエラーが発生しました: {str(e)}'}), 500

@app.route('/api/predict-proficiency', methods=['POST'])
def predict_proficiency():
    """コードテキストから主要言語と習熟度を予測して返す"""
    try:
        payload = request.get_json(silent=True) or {}
        code_text = payload.get('code_text', '')
        if not code_text.strip():
            return jsonify({'error': 'code_text が空です'}), 400

        if not os.getenv('OPENAI_API_KEY'):
            return jsonify({'error': 'OPENAI_API_KEY が設定されていません'}), 500

        system_prompt = (
            'あなたはシニアソフトウェアエンジニアです。以下のコードを分析し、\n'
            '1. 主要なプログラミング言語\n'
            '2. 推定される習熟度（1から5の5段階評価）\n'
            'を判断してください。\n\n'
            '判断基準は、コードの量、可読性（変数名やコメント）、アルゴリズムや処理構造の複雑さ、'
            '使用されているライブラリやフレームワークの量・種類などを総合的に考慮してください。\n\n'
            '回答は必ず以下のJSON形式のみで出力してください。\n'
            '{"language": "言語名", "proficiency": 習熟度}'
        )

        user_content = f"---\n{code_text}"

        completion = client.chat.completions.create(
            model='gpt-4o-mini',
            messages=[
                { 'role': 'system', 'content': system_prompt },
                { 'role': 'user', 'content': user_content }
            ],
            temperature=0.2,
        )

        content = completion.choices[0].message.content if completion.choices else ''
        # 念のためJSON以外が含まれる場合に備えトリム
        try:
            result_json = json.loads(content)
        except Exception:
            # 余計なテキストを取り除く簡易フォールバック
            start = content.find('{')
            end = content.rfind('}')
            if start != -1 and end != -1 and end > start:
                result_json = json.loads(content[start:end+1])
            else:
                return jsonify({'error': 'LLMレスポンスの解析に失敗しました', 'raw': content}), 500

        # language: str, proficiency: int のみを返す
        language = str(result_json.get('language', '')).strip()
        proficiency = int(result_json.get('proficiency', 0))
        return jsonify({ 'language': language, 'proficiency': proficiency })
    except Exception as e:
        return jsonify({'error': f'予測処理中にエラーが発生しました: {str(e)}'}), 500

@app.route('/api/skillmap-options', methods=['GET'])
def get_skillmap_options():
    """Return canonical dropdown metadata used by the skillmap UI."""
    return jsonify(SKILLMAP_OPTIONS)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

