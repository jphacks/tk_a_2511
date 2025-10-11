"""
SkillMap関連のAPIエンドポイント
"""
import logging
from flask import Blueprint, request, jsonify, send_file
from app.services.skillmap_service import SkillMapService
from app.services.html_template_service import HTMLTemplateService

logger = logging.getLogger(__name__)

# Blueprintの作成
skillmap_bp = Blueprint('skillmap', __name__, url_prefix='/api')


@skillmap_bp.route('/generate-skillmap', methods=['POST'])
def generate_skillmap():
    """
    .skillmap ファイルを生成するAPI
    リクエストボディのJSONデータをファイル形式で返却
    """
    try:
        # リクエストボディからJSONデータを取得
        data = request.get_json()
        
        if not data:
            logger.warning("Empty JSON data received")
            return jsonify({'error': 'JSONデータが提供されていません'}), 400
        
        # SkillMapサービスを使用してファイルを生成
        file_buffer = SkillMapService.generate_skillmap_file(data)
        
        # レスポンスを作成（ファイルダウンロード用のヘッダーを設定）
        response = send_file(
            file_buffer,
            as_attachment=True,
            download_name='skill.skillmap',
            mimetype='application/json'
        )
        
        logger.info("SkillMap file generated and sent successfully")
        return response
        
    except ValueError as e:
        logger.warning(f"Validation error in generate_skillmap: {str(e)}")
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        logger.error(f"Unexpected error in generate_skillmap: {str(e)}")
        return jsonify({'error': f'ファイル生成中にエラーが発生しました: {str(e)}'}), 500


@skillmap_bp.route('/generate-html-profile', methods=['POST'])
def generate_html_profile():
    """
    HTMLプロフィールファイルを生成するAPI
    リクエストボディのJSONデータからインタラクティブなHTMLを生成
    """
    try:
        # リクエストボディからJSONデータを取得
        data = request.get_json()
        
        if not data:
            logger.warning("Empty JSON data received for HTML profile")
            return jsonify({'error': 'JSONデータが提供されていません'}), 400
        
        # SkillMapサービスを使用してHTMLファイルを生成
        file_buffer = SkillMapService.generate_html_profile(data)
        
        # ファイル名を生成（プロフィール名があれば使用）
        profile_name = data.get('profile', {}).get('name', 'skillmap')
        # ファイル名に使えない文字を除去
        safe_name = ''.join(c for c in profile_name if c.isalnum() or c in (' ', '-', '_')).strip()
        filename = f"{safe_name}_profile.html" if safe_name else "skillmap_profile.html"
        
        # レスポンスを作成（ファイルダウンロード用のヘッダーを設定）
        response = send_file(
            file_buffer,
            as_attachment=True,
            download_name=filename,
            mimetype='text/html'
        )
        
        logger.info(f"HTML profile generated and sent successfully: {filename}")
        return response
        
    except ValueError as e:
        logger.warning(f"Validation error in generate_html_profile: {str(e)}")
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        logger.error(f"Unexpected error in generate_html_profile: {str(e)}")
        return jsonify({'error': f'HTMLプロフィール生成中にエラーが発生しました: {str(e)}'}), 500


@skillmap_bp.route('/parse-skillmap', methods=['POST'])
def parse_skillmap():
    """
    .skillmap ファイルを解析するAPI
    multipart/form-dataでアップロードされたファイルをJSONとしてパース
    """
    try:
        # アップロードされたファイルを取得
        if 'file' not in request.files:
            logger.warning("No file provided in request")
            return jsonify({'error': 'ファイルが提供されていません'}), 400
        
        file = request.files['file']
        
        # SkillMapサービスを使用してファイルを解析
        parsed_data = SkillMapService.parse_skillmap_file(file)
        
        # 解析されたデータを返却
        logger.info("SkillMap file parsed successfully")
        return jsonify(parsed_data)
        
    except ValueError as e:
        logger.warning(f"Validation error in parse_skillmap: {str(e)}")
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        logger.error(f"Unexpected error in parse_skillmap: {str(e)}")
        return jsonify({'error': f'ファイル解析中にエラーが発生しました: {str(e)}'}), 500


@skillmap_bp.route('/skillmap-info', methods=['POST'])
def get_skillmap_info():
    """
    SkillMapデータの情報を取得するAPI
    """
    try:
        data = request.get_json()

        
        if not data:
            return jsonify({'error': 'JSONデータが提供されていません'}), 400
        
        # ファイル情報を取得
        file_info = SkillMapService.get_file_info(data)
        
        # データの検証結果も含める
        is_valid = SkillMapService.validate_skillmap_data(data)
        
        response_data = {
            'file_info': file_info,
            'is_valid': is_valid,
            'data_type': type(data).__name__
        }
        
        logger.info("SkillMap info retrieved successfully")
        return jsonify(response_data)
        
    except Exception as e:
        logger.error(f"Error in get_skillmap_info: {str(e)}")
        return jsonify({'error': f'情報取得中にエラーが発生しました: {str(e)}'}), 500


@skillmap_bp.route('/parse-html', methods=['POST'])
def parse_html():
    """
    HTMLファイルからSkillMapデータを抽出するAPI
    multipart/form-dataでアップロードされたHTMLファイルを解析
    """
    try:
        # アップロードされたファイルを取得
        if 'file' not in request.files:
            logger.warning("No file provided in parse-html request")
            return jsonify({'error': 'ファイルが提供されていません'}), 400
        
        file = request.files['file']
        
        # ファイルの基本検証
        if not file.filename:
            logger.warning("No filename in parse-html request")
            return jsonify({'error': 'ファイルが選択されていません'}), 400
        
        if not file.filename.endswith('.html'):
            logger.warning(f"Invalid file type: {file.filename}")
            return jsonify({'error': 'HTMLファイル(.html)をアップロードしてください'}), 400
        
        # ファイルサイズチェック（10MB制限）
        file.seek(0, 2)  # ファイル末尾に移動
        file_size = file.tell()
        file.seek(0)  # ファイル先頭に戻す
        
        if file_size > 10 * 1024 * 1024:  # 10MB
            logger.warning(f"File too large: {file_size} bytes")
            return jsonify({'error': 'ファイルサイズが大きすぎます（最大10MB）'}), 400
        
        # HTMLコンテンツを読み取り
        html_content = file.read().decode('utf-8')
        
        # HTMLTemplateServiceを使用してパース
        parsed_data = HTMLTemplateService.parse_html_file(html_content)
        
        # 解析されたデータを返却
        logger.info(f"HTML file parsed successfully: {file.filename}")
        return jsonify(parsed_data)
        
    except ValueError as e:
        logger.warning(f"Validation error in parse_html: {str(e)}")
        return jsonify({'error': str(e)}), 400
    except UnicodeDecodeError as e:
        logger.error(f"Encoding error in parse_html: {str(e)}")
        return jsonify({'error': 'ファイルの文字コードが不正です。UTF-8形式のHTMLファイルをアップロードしてください'}), 400
    except Exception as e:
        logger.error(f"Unexpected error in parse_html: {str(e)}")
        return jsonify({'error': f'HTMLファイル解析中にエラーが発生しました: {str(e)}'}), 500
