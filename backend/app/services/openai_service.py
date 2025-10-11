"""
OpenAI APIサービス
"""
import json
import logging
from typing import Dict, Any, Optional
from openai import OpenAI

logger = logging.getLogger(__name__)


class OpenAIService:
    """OpenAI APIサービスクラス"""
    
    def __init__(self, api_key: str, model: str = 'gpt-4o-mini', temperature: float = 0.2):
        """
        OpenAIサービスを初期化
        
        Args:
            api_key: OpenAI API キー
            model: 使用するモデル名
            temperature: 生成の温度パラメータ
        """
        if not api_key:
            raise ValueError("OpenAI API key is required")
        
        self.client = OpenAI(api_key=api_key)
        self.model = model
        self.temperature = temperature
        logger.info(f"OpenAI service initialized with model: {model}")
    
    def predict_code_proficiency(self, code_text: str) -> Dict[str, Any]:
        """
        コードテキストから主要言語と習熟度を予測
        
        Args:
            code_text: 分析するコードテキスト
        
        Returns:
            言語と習熟度を含む辞書 {'language': str, 'proficiency': int}
        
        Raises:
            Exception: API呼び出しまたは応答解析でエラーが発生した場合
        """
        if not code_text.strip():
            raise ValueError("コードテキストが空です")
        
        system_prompt = self._get_proficiency_system_prompt()
        user_content = f"---\n{code_text}"
        
        try:
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {'role': 'system', 'content': system_prompt},
                    {'role': 'user', 'content': user_content}
                ],
                temperature=self.temperature,
            )
            
            content = completion.choices[0].message.content if completion.choices else ''
            logger.info(f"OpenAI API call successful. Response length: {len(content)}")
            
            # JSON応答を解析
            result = self._parse_proficiency_response(content)
            
            # 結果の検証
            self._validate_proficiency_result(result)
            
            return result
            
        except Exception as e:
            logger.error(f"OpenAI API call failed: {str(e)}")
            raise Exception(f"習熟度予測中にエラーが発生しました: {str(e)}")
    
    def _get_proficiency_system_prompt(self) -> str:
        """習熟度予測用のシステムプロンプトを取得"""
        return (
            'あなたはシニアソフトウェアエンジニアです。以下のコードを分析し、\n'
            '1. 主要なプログラミング言語\n'
            '2. 推定される習熟度（1から5の5段階評価）\n'
            'を判断してください。\n\n'
            '判断基準は、コードの量、可読性（変数名やコメント）、アルゴリズムや処理構造の複雑さ、'
            '使用されているライブラリやフレームワークの量・種類などを総合的に考慮してください。\n\n'
            '回答は必ず以下のJSON形式のみで出力してください。\n'
            '{"language": "言語名", "proficiency": 習熟度}'
        )
    
    def _parse_proficiency_response(self, content: str) -> Dict[str, Any]:
        """
        OpenAI APIの応答を解析してJSON形式で返す
        
        Args:
            content: API応答内容
        
        Returns:
            解析されたJSON辞書
        
        Raises:
            Exception: JSON解析に失敗した場合
        """
        try:
            # 直接JSON解析を試行
            result_json = json.loads(content)
            return result_json
        except json.JSONDecodeError:
            # フォールバック: JSONブロックを抽出
            try:
                start = content.find('{')
                end = content.rfind('}')
                if start != -1 and end != -1 and end > start:
                    json_content = content[start:end+1]
                    result_json = json.loads(json_content)
                    logger.info("Successfully parsed JSON from fallback method")
                    return result_json
                else:
                    raise Exception("有効なJSONブロックが見つかりません")
            except Exception as fallback_error:
                logger.error(f"JSON parsing fallback failed: {str(fallback_error)}")
                raise Exception(f"LLMレスポンスの解析に失敗しました。Raw response: {content}")
    
    def _validate_proficiency_result(self, result: Dict[str, Any]) -> None:
        """
        習熟度予測結果を検証
        
        Args:
            result: 検証する結果辞書
        
        Raises:
            ValueError: 結果が無効な場合
        """
        if 'language' not in result or 'proficiency' not in result:
            raise ValueError("応答に必要なフィールド（language, proficiency）が含まれていません")
        
        language = result.get('language', '').strip()
        if not language:
            raise ValueError("言語名が空です")
        
        try:
            proficiency = int(result.get('proficiency', 0))
            if not (1 <= proficiency <= 5):
                raise ValueError(f"習熟度は1-5の範囲で指定してください。取得値: {proficiency}")
        except (ValueError, TypeError) as e:
            raise ValueError(f"習熟度の値が無効です: {str(e)}")
        
        logger.info(f"Validation passed - Language: {language}, Proficiency: {proficiency}")
    
    def analyze_text(self, text: str, prompt: str, max_tokens: Optional[int] = None) -> str:
        """
        汎用的なテキスト分析機能
        
        Args:
            text: 分析するテキスト
            prompt: 分析用のプロンプト
            max_tokens: 最大トークン数（オプション）
        
        Returns:
            分析結果
        """
        try:
            messages = [
                {'role': 'system', 'content': prompt},
                {'role': 'user', 'content': text}
            ]
            
            kwargs = {
                'model': self.model,
                'messages': messages,
                'temperature': self.temperature,
            }
            
            if max_tokens:
                kwargs['max_tokens'] = max_tokens
            
            completion = self.client.chat.completions.create(**kwargs)
            
            result = completion.choices[0].message.content if completion.choices else ''
            logger.info(f"Text analysis completed. Response length: {len(result)}")
            
            return result
            
        except Exception as e:
            logger.error(f"Text analysis failed: {str(e)}")
            raise Exception(f"テキスト分析中にエラーが発生しました: {str(e)}")
