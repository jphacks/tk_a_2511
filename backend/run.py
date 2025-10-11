"""
アプリケーションのエントリーポイント
"""
import os
from app import create_app
from app.config.settings import get_config

# 環境変数から設定を取得
config_name = os.getenv('FLASK_ENV', 'development')

# アプリケーションを作成
app = create_app(config_name)

if __name__ == '__main__':
    # 設定を取得
    config = get_config(config_name)
    
    # アプリケーション情報を表示
    print(f"🚀 Starting Flask application...")
    print(f"📦 Environment: {config_name}")
    print(f"🔧 Debug mode: {config.DEBUG}")
    print(f"🌐 Host: {config.HOST}")
    print(f"🔌 Port: {config.PORT}")
    print(f"🔑 OpenAI API configured: {'✅' if config.OPENAI_API_KEY else '❌'}")
    print(f"👁️  Tesseract configured: {'✅' if config.TESSERACT_CMD else '⚠️  (using default)'}")
    print("-" * 50)
    
    # サーバーを起動
    try:
        app.run(
            debug=config.DEBUG,
            host=config.HOST,
            port=config.PORT
        )
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"❌ Failed to start server: {e}")
        exit(1)
