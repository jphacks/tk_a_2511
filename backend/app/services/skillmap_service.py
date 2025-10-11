"""
SkillMapファイル処理サービス
"""
import json
import io
import logging
from typing import Dict, Any, BinaryIO
from werkzeug.datastructures import FileStorage

logger = logging.getLogger(__name__)


class SkillMapService:
    """SkillMapファイル処理サービスクラス"""
    
    @staticmethod
    def generate_skillmap_file(data: Dict[str, Any]) -> io.BytesIO:
        """
        辞書データから.skillmapファイルを生成
        
        Args:
            data: SkillMapデータの辞書
        
        Returns:
            生成されたファイルのBytesIOオブジェクト
        
        Raises:
            ValueError: データが無効な場合
            Exception: ファイル生成でエラーが発生した場合
        """
        if not data:
            raise ValueError('SkillMapデータが提供されていません')
        
        try:
            # JSONデータを文字列に変換
            json_string = json.dumps(data, ensure_ascii=False, indent=2)
            
            # メモリ上でファイルを作成
            file_buffer = io.BytesIO()
            file_buffer.write(json_string.encode('utf-8'))
            file_buffer.seek(0)
            
            logger.info(f"SkillMap file generated successfully. Size: {len(json_string)} bytes")
            return file_buffer
            
        except Exception as e:
            logger.error(f"SkillMap file generation failed: {str(e)}")
            raise Exception(f'SkillMapファイル生成中にエラーが発生しました: {str(e)}')
    
    @staticmethod
    def parse_skillmap_file(file: FileStorage) -> Dict[str, Any]:
        """
        .skillmapファイルを解析してデータを取得
        
        Args:
            file: アップロードされたファイル
        
        Returns:
            解析されたSkillMapデータの辞書
        
        Raises:
            ValueError: ファイルが無効な場合
            Exception: ファイル解析でエラーが発生した場合
        """
        # ファイルの基本検証
        SkillMapService._validate_uploaded_file(file)
        
        try:
            # ファイル内容を読み取り
            file_content = file.read().decode('utf-8')
            
            if not file_content.strip():
                raise ValueError('ファイルが空です')
            
            # JSONとしてパース
            try:
                parsed_data = json.loads(file_content)
                logger.info(f"SkillMap file parsed successfully. Keys: {list(parsed_data.keys()) if isinstance(parsed_data, dict) else 'Not a dict'}")
                return parsed_data
            except json.JSONDecodeError as e:
                logger.error(f"JSON parsing failed: {str(e)}")
                raise ValueError(f'JSONの解析に失敗しました: {str(e)}')
                
        except Exception as e:
            if isinstance(e, ValueError):
                raise
            logger.error(f"SkillMap file parsing failed: {str(e)}")
            raise Exception(f'SkillMapファイル解析中にエラーが発生しました: {str(e)}')
    
    @staticmethod
    def _validate_uploaded_file(file: FileStorage) -> None:
        """
        アップロードされたファイルを検証
        
        Args:
            file: 検証するファイル
        
        Raises:
            ValueError: ファイルが無効な場合
        """
        if not file:
            raise ValueError('ファイルが提供されていません')
        
        if not file.filename:
            raise ValueError('ファイルが選択されていません')
        
        if not file.filename.endswith('.skillmap'):
            raise ValueError('.skillmapファイルをアップロードしてください')
        
        # ファイルサイズの簡易チェック（空ファイルの検出）
        file.seek(0, 2)  # ファイル末尾に移動
        file_size = file.tell()
        file.seek(0)  # ファイル先頭に戻す
        
        if file_size == 0:
            raise ValueError('空のファイルはアップロードできません')
        
        logger.info(f"File validation passed. Filename: {file.filename}, Size: {file_size} bytes")
    
    @staticmethod
    def validate_skillmap_data(data: Dict[str, Any]) -> bool:
        """
        SkillMapデータの構造を検証
        
        Args:
            data: 検証するデータ
        
        Returns:
            有効なデータの場合True
        """
        try:
            # 基本的な構造検証
            if not isinstance(data, dict):
                logger.warning("SkillMap data is not a dictionary")
                return False
            
            # 必要に応じて、ここでSkillMapの具体的な構造を検証
            # 例: 必須フィールドの存在確認など
            
            logger.info("SkillMap data validation passed")
            return True
            
        except Exception as e:
            logger.error(f"SkillMap data validation failed: {str(e)}")
            return False
    
    @staticmethod
    def get_file_info(data: Dict[str, Any]) -> Dict[str, Any]:
        """
        SkillMapデータからファイル情報を取得
        
        Args:
            data: SkillMapデータ
        
        Returns:
            ファイル情報の辞書
        """
        try:
            json_string = json.dumps(data, ensure_ascii=False, indent=2)
            
            info = {
                'size_bytes': len(json_string.encode('utf-8')),
                'size_kb': round(len(json_string.encode('utf-8')) / 1024, 2),
                'keys_count': len(data) if isinstance(data, dict) else 0,
                'json_formatted': True
            }
            
            logger.info(f"File info generated: {info}")
            return info
            
        except Exception as e:
            logger.error(f"Failed to generate file info: {str(e)}")
            return {'error': str(e)}
