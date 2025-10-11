"""
Flaskアプリケーションのファクトリー
"""
import logging
import os
from flask import Flask, request
from flask_cors import CORS
from app.config.settings import get_config
from app.api.skillmap_routes import skillmap_bp
from app.api.ocr_routes import ocr_bp
from app.api.health_routes import health_bp


def create_app(config_name=None):
    """
    Flaskアプリケーションを作成・設定する
    
    Args:
        config_name: 設定環境名 ('development', 'production', 'testing')
    
    Returns:
        設定済みのFlaskアプリケーション
    """
    app = Flask(__name__)
    
    # 設定を読み込み
    config = get_config(config_name)
    app.config.from_object(config)
    
    # ログ設定
    setup_logging(app, config)
    
    # CORS設定
    setup_cors(app, config)
    
    # Blueprintの登録
    register_blueprints(app)
    
    # エラーハンドラーの設定
    setup_error_handlers(app)
    
    # リクエスト/レスポンスの処理設定
    setup_request_handlers(app)
    
    app.logger.info(f"Flask application created with config: {config.__class__.__name__}")
    
    return app


def setup_logging(app, config):
    """ログ設定"""
    # ログレベルの設定
    log_level = logging.DEBUG if config.DEBUG else logging.INFO
    logging.basicConfig(
        level=log_level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # Flaskのログレベルも設定
    app.logger.setLevel(log_level)


def setup_cors(app, config):
    """CORS設定"""
    # CORS_ORIGINSが '*' の場合は、すべてのオリジンを許可
    if config.CORS_ORIGINS == '*':
        cors_config = {
            'origins': True,  # すべてのオリジンを許可
            'methods': ['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS'],
            'allow_headers': ['Content-Type', 'Authorization', 'X-Requested-With'],
            'supports_credentials': False,
            'max_age': 600  # プリフライトリクエストのキャッシュ時間
        }
    else:
        # 特定のオリジンのみ許可
        origins_list = [origin.strip() for origin in config.CORS_ORIGINS.split(',')]
        cors_config = {
            'origins': origins_list,
            'methods': ['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS'],
            'allow_headers': ['Content-Type', 'Authorization', 'X-Requested-With'],
            'supports_credentials': True,
            'max_age': 600  # プリフライトリクエストのキャッシュ時間
        }
    
    CORS(app, **cors_config)
    app.logger.info(f"CORS configured with origins: {origins_list if config.CORS_ORIGINS != '*' else 'ALL'}")


def register_blueprints(app):
    """Blueprintの登録"""
    # API Blueprint群を登録
    app.register_blueprint(skillmap_bp)
    app.register_blueprint(ocr_bp)
    app.register_blueprint(health_bp)
    
    app.logger.info("All blueprints registered successfully")


def setup_error_handlers(app):
    """エラーハンドラーの設定"""
    
    @app.errorhandler(400)
    def bad_request(error):
        app.logger.warning(f"Bad request: {error}")
        return {
            'error': 'Bad Request',
            'message': '不正なリクエストです',
            'status_code': 400
        }, 400
    
    @app.errorhandler(404)
    def not_found(error):
        app.logger.warning(f"Not found: {error}")
        return {
            'error': 'Not Found',
            'message': 'リクエストされたリソースが見つかりません',
            'status_code': 404
        }, 404
    
    @app.errorhandler(405)
    def method_not_allowed(error):
        app.logger.warning(f"Method not allowed: {error}")
        return {
            'error': 'Method Not Allowed',
            'message': '許可されていないHTTPメソッドです',
            'status_code': 405
        }, 405
    
    @app.errorhandler(413)
    def request_entity_too_large(error):
        app.logger.warning(f"Request entity too large: {error}")
        return {
            'error': 'Request Entity Too Large',
            'message': 'アップロードファイルのサイズが大きすぎます',
            'status_code': 413
        }, 413
    
    @app.errorhandler(500)
    def internal_server_error(error):
        app.logger.error(f"Internal server error: {error}")
        return {
            'error': 'Internal Server Error',
            'message': 'サーバー内部エラーが発生しました',
            'status_code': 500
        }, 500


def setup_request_handlers(app):
    """リクエスト/レスポンス処理の設定"""
    
    @app.before_request
    def before_request():
        """リクエスト前の処理"""
        # プリフライトリクエストの処理
        if request.method == "OPTIONS":
            response = app.make_default_options_response()
            headers = response.headers
            
            origin = request.headers.get('Origin')
            if origin:
                headers['Access-Control-Allow-Origin'] = origin
                headers['Access-Control-Allow-Methods'] = 'GET, POST, PUT, DELETE, OPTIONS'
                headers['Access-Control-Allow-Headers'] = 'Content-Type, Authorization, X-Requested-With'
                headers['Access-Control-Max-Age'] = '600'
            
            return response
        
        # リクエストログ（開発環境のみ）
        if app.config.get('DEBUG'):
            app.logger.debug(f"Request: {request.method} {request.url}")
    
    @app.after_request
    def after_request(response):
        """レスポンス後の処理"""
        # セキュリティヘッダーの追加
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-Frame-Options'] = 'DENY'
        response.headers['X-XSS-Protection'] = '1; mode=block'
        
        # レスポンスログ（開発環境のみ）
        if app.config.get('DEBUG'):
            app.logger.debug(f"Response: {response.status_code}")
        
        return response


# アプリケーションのインスタンスを作成（開発用）
app = create_app()


if __name__ == '__main__':
    # 設定を取得
    config = get_config()
    
    # サーバーを起動
    app.run(
        debug=config.DEBUG,
        host=config.HOST,
        port=config.PORT
    )
