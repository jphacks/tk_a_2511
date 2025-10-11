"""
OCR（光学文字認識）サービス
"""
import pytesseract
from PIL import Image
from typing import Optional
import logging

logger = logging.getLogger(__name__)


class OCRService:
    """OCRサービスクラス"""
    
    def __init__(self, tesseract_cmd: Optional[str] = None):
        """
        OCRサービスを初期化
        
        Args:
            tesseract_cmd: Tesseractコマンドのパス（Windowsなどで必要）
        """
        if tesseract_cmd:
            pytesseract.pytesseract.tesseract_cmd = tesseract_cmd
            logger.info(f"Tesseract command path set to: {tesseract_cmd}")
    
    def extract_text_from_image(self, image: Image.Image, lang: str = 'eng') -> str:
        """
        画像からテキストを抽出
        
        Args:
            image: PIL Imageオブジェクト
            lang: OCRで使用する言語（デフォルト: 英語）
        
        Returns:
            抽出されたテキスト
        
        Raises:
            Exception: OCR処理でエラーが発生した場合
        """
        try:
            # OCR実行
            extracted_text = pytesseract.image_to_string(image, lang=lang)
            logger.info(f"OCR completed successfully. Text length: {len(extracted_text)}")
            return extracted_text
        except Exception as e:
            logger.error(f"OCR processing failed: {str(e)}")
            raise Exception(f"OCR処理中にエラーが発生しました: {str(e)}")
    
    def extract_code_from_image(self, image: Image.Image) -> str:
        """
        画像からコードテキストを抽出（コード用に最適化）
        
        Args:
            image: PIL Imageオブジェクト
        
        Returns:
            抽出されたコードテキスト
        """
        # コード認識に適した設定でOCR実行
        # 英数字中心を想定し、より正確な認識のためのオプションを設定
        try:
            config = '--psm 6 -c tessedit_char_whitelist=0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%^&*()_+-=[]{}|;:,.<>?/~`" \t\n'
            extracted_text = pytesseract.image_to_string(image, config=config)
            logger.info(f"Code OCR completed successfully. Text length: {len(extracted_text)}")
            return extracted_text
        except Exception as e:
            logger.warning(f"Code-optimized OCR failed, falling back to standard OCR: {str(e)}")
            # フォールバック: 標準のOCR
            return self.extract_text_from_image(image)
    
    def validate_image(self, image: Image.Image) -> bool:
        """
        画像が有効かどうかを検証
        
        Args:
            image: PIL Imageオブジェクト
        
        Returns:
            有効な画像の場合True
        """
        try:
            # 画像の基本的な検証
            if image.size[0] == 0 or image.size[1] == 0:
                return False
            
            # 画像フォーマットの確認
            if image.format not in ['PNG', 'JPEG', 'JPG', 'GIF', 'BMP', 'TIFF']:
                logger.warning(f"Unsupported image format: {image.format}")
            
            return True
        except Exception as e:
            logger.error(f"Image validation failed: {str(e)}")
            return False
