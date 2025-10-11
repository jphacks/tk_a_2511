"""
OCR関連のAPIエンドポイント
"""
import logging
from flask import Blueprint, request, jsonify
from PIL import Image
from app.services.ocr_service import OCRService
from app.services.openai_service import OpenAIService
from app.config.settings import get_config

logger = logging.getLogger(__name__)

# Blueprintの作成
ocr_bp = Blueprint('ocr', __name__, url_prefix='/api')

# 設定を取得
config = get_config()

# サービスのインスタンスを作成
ocr_service = OCRService(tesseract_cmd=config.TESSERACT_CMD)


@ocr_bp.route('/ocr-code-from-image', methods=['POST'])
def ocr_code_from_image():
    """画像からコードテキストを抽出して返す"""
    try:
        if 'file' not in request.files:
            logger.warning("No image file provided in request")
            return jsonify({'error': '画像ファイルが提供されていません'}), 400

        file = request.files['file']
        
        if file.filename == '':
            logger.warning("No file selected")
            return jsonify({'error': 'ファイルが選択されていません'}), 400

        # 画像を開く
        try:
            image = Image.open(file.stream)
        except Exception as e:
            logger.warning(f"Failed to open image: {str(e)}")
            return jsonify({'error': '画像ファイルを開けませんでした'}), 400

        # 画像の検証
        if not ocr_service.validate_image(image):
            logger.warning("Invalid image provided")
            return jsonify({'error': '無効な画像ファイルです'}), 400

        # OCRでコードテキストを抽出
        code_text = ocr_service.extract_code_from_image(image)

        logger.info(f"OCR completed successfully. Extracted text length: {len(code_text)}")
        return jsonify({'code_text': code_text})
        
    except Exception as e:
        logger.error(f"Unexpected error in ocr_code_from_image: {str(e)}")
        return jsonify({'error': f'OCR処理中にエラーが発生しました: {str(e)}'}), 500


@ocr_bp.route('/ocr-text-from-image', methods=['POST'])
def ocr_text_from_image():
    """画像から一般的なテキストを抽出して返す"""
    try:
        if 'file' not in request.files:
            logger.warning("No image file provided in request")
            return jsonify({'error': '画像ファイルが提供されていません'}), 400

        file = request.files['file']
        
        if file.filename == '':
            logger.warning("No file selected")
            return jsonify({'error': 'ファイルが選択されていません'}), 400

        # 言語パラメータを取得（オプション）
        lang = request.form.get('lang', 'eng')

        # 画像を開く
        try:
            image = Image.open(file.stream)
        except Exception as e:
            logger.warning(f"Failed to open image: {str(e)}")
            return jsonify({'error': '画像ファイルを開けませんでした'}), 400

        # 画像の検証
        if not ocr_service.validate_image(image):
            logger.warning("Invalid image provided")
            return jsonify({'error': '無効な画像ファイルです'}), 400

        # OCRでテキストを抽出
        extracted_text = ocr_service.extract_text_from_image(image, lang=lang)

        logger.info(f"OCR completed successfully. Extracted text length: {len(extracted_text)}")
        return jsonify({
            'text': extracted_text,
            'language': lang
        })
        
    except Exception as e:
        logger.error(f"Unexpected error in ocr_text_from_image: {str(e)}")
        return jsonify({'error': f'OCR処理中にエラーが発生しました: {str(e)}'}), 500


@ocr_bp.route('/predict-proficiency', methods=['POST'])
def predict_proficiency():
    """コードテキストから主要言語と習熟度を予測して返す"""
    try:
        payload = request.get_json(silent=True) or {}
        code_text = payload.get('code_text', '')
        
        if not code_text.strip():
            logger.warning("Empty code_text provided")
            return jsonify({'error': 'code_text が空です'}), 400

        if not config.OPENAI_API_KEY:
            logger.error("OpenAI API key not configured")
            return jsonify({'error': 'OPENAI_API_KEY が設定されていません'}), 500

        # OpenAIサービスのインスタンスを作成
        openai_service = OpenAIService(
            api_key=config.OPENAI_API_KEY,
            model=config.OPENAI_MODEL,
            temperature=config.OPENAI_TEMPERATURE
        )

        # 習熟度を予測
        result = openai_service.predict_code_proficiency(code_text)

        logger.info(f"Proficiency prediction completed: {result}")
        return jsonify(result)
        
    except ValueError as e:
        logger.warning(f"Validation error in predict_proficiency: {str(e)}")
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        logger.error(f"Unexpected error in predict_proficiency: {str(e)}")
        return jsonify({'error': f'予測処理中にエラーが発生しました: {str(e)}'}), 500
