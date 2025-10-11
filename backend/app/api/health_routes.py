"""
ヘルスチェック関連のAPIエンドポイント
"""
import logging
import os
from datetime import datetime
from flask import Blueprint, jsonify
from app.config.settings import get_config

logger = logging.getLogger(__name__)

# Blueprintの作成
health_bp = Blueprint('health', __name__)

# 設定を取得
config = get_config()


@health_bp.route('/health', methods=['GET'])
def health_check():
    """基本的なヘルスチェック用エンドポイント"""
    try:
        return jsonify({
            'status': 'OK',
            'message': 'サーバーは正常に動作しています',
            'timestamp': datetime.utcnow().isoformat(),
            'version': '1.0.0'
        })
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        return jsonify({
            'status': 'ERROR',
            'message': f'ヘルスチェックでエラーが発生しました: {str(e)}',
            'timestamp': datetime.utcnow().isoformat()
        }), 500


@health_bp.route('/health/detailed', methods=['GET'])
def detailed_health_check():
    """詳細なヘルスチェック用エンドポイント"""
    try:
        # 各サービスの状態をチェック
        services_status = {}
        
        # OpenAI API キーの設定確認
        services_status['openai'] = {
            'configured': bool(config.OPENAI_API_KEY),
            'model': config.OPENAI_MODEL
        }
        
        # Tesseractの設定確認
        services_status['tesseract'] = {
            'configured': bool(config.TESSERACT_CMD),
            'command_path': config.TESSERACT_CMD or 'default'
        }
        
        # 環境設定の確認
        environment_info = {
            'debug_mode': config.DEBUG,
            'host': config.HOST,
            'port': config.PORT,
            'cors_origins': config.CORS_ORIGINS,
            'max_content_length': config.MAX_CONTENT_LENGTH
        }
        
        # システム情報
        system_info = {
            'python_version': os.sys.version,
            'platform': os.name,
            'working_directory': os.getcwd()
        }
        
        overall_status = 'OK'
        issues = []
        
        # 問題のチェック
        if not config.OPENAI_API_KEY:
            issues.append('OpenAI API key not configured')
        
        if issues:
            overall_status = 'WARNING'
        
        return jsonify({
            'status': overall_status,
            'message': 'サーバーは正常に動作しています' if overall_status == 'OK' else '一部の設定に問題があります',
            'timestamp': datetime.utcnow().isoformat(),
            'version': '1.0.0',
            'services': services_status,
            'environment': environment_info,
            'system': system_info,
            'issues': issues
        })
        
    except Exception as e:
        logger.error(f"Detailed health check failed: {str(e)}")
        return jsonify({
            'status': 'ERROR',
            'message': f'詳細ヘルスチェックでエラーが発生しました: {str(e)}',
            'timestamp': datetime.utcnow().isoformat()
        }), 500


@health_bp.route('/health/ready', methods=['GET'])
def readiness_check():
    """Readiness probe用エンドポイント（Kubernetes等で使用）"""
    try:
        # 必要なサービスが利用可能かチェック
        ready = True
        issues = []
        
        # OpenAI API キーが設定されているかチェック
        if not config.OPENAI_API_KEY:
            ready = False
            issues.append('OpenAI API key not configured')
        
        status_code = 200 if ready else 503
        
        return jsonify({
            'ready': ready,
            'issues': issues,
            'timestamp': datetime.utcnow().isoformat()
        }), status_code
        
    except Exception as e:
        logger.error(f"Readiness check failed: {str(e)}")
        return jsonify({
            'ready': False,
            'issues': [f'Readiness check error: {str(e)}'],
            'timestamp': datetime.utcnow().isoformat()
        }), 503


@health_bp.route('/health/live', methods=['GET'])
def liveness_check():
    """Liveness probe用エンドポイント（Kubernetes等で使用）"""
    try:
        return jsonify({
            'alive': True,
            'timestamp': datetime.utcnow().isoformat()
        })
    except Exception as e:
        logger.error(f"Liveness check failed: {str(e)}")
        return jsonify({
            'alive': False,
            'error': str(e),
            'timestamp': datetime.utcnow().isoformat()
        }), 500
