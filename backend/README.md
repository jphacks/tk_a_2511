# SkillMap Backend API

このプロジェクトは、スキルマップ生成・解析、OCR、AI習熟度予測機能を提供するFlask RESTful APIです。

## 📁 プロジェクト構造

```
backend/
├── app/                    # メインアプリケーションパッケージ
│   ├── __init__.py        # アプリケーションファクトリー
│   ├── api/               # APIエンドポイント（Blueprint）
│   │   ├── __init__.py
│   │   ├── skillmap_routes.py  # SkillMap関連API
│   │   ├── ocr_routes.py       # OCR関連API
│   │   └── health_routes.py    # ヘルスチェックAPI
│   ├── services/          # ビジネスロジック層
│   │   ├── __init__.py
│   │   ├── skillmap_service.py # SkillMapファイル処理
│   │   ├── ocr_service.py      # OCR処理
│   │   └── openai_service.py   # OpenAI API連携
│   ├── config/            # 設定管理
│   │   ├── __init__.py
│   │   └── settings.py    # 環境別設定
│   └── utils/             # ユーティリティ（将来の拡張用）
│       └── __init__.py
├── run.py                 # アプリケーションエントリーポイント
├── requirements.txt       # 依存関係
├── app_legacy.py         # 旧版のapp.py（バックアップ）
└── venv/                 # 仮想環境
```

## 🚀 セットアップ

### 1. 仮想環境の活性化
```bash
source venv/bin/activate  # Linux/Mac
# または
venv\Scripts\activate     # Windows
```

### 2. 依存関係のインストール
```bash
pip install -r requirements.txt
```

### 3. 環境変数の設定
`.env`ファイルを作成し、以下の環境変数を設定してください：

```env
# 必須設定
OPENAI_API_KEY=your_openai_api_key_here

# オプション設定
FLASK_ENV=development
DEBUG=true
HOST=0.0.0.0
PORT=5000
CORS_ORIGINS=*

# Tesseract設定（Windowsなど必要な場合）
TESSERACT_CMD=/usr/local/bin/tesseract

# セキュリティ設定
SECRET_KEY=your-secret-key-here
```

### 4. アプリケーションの起動
```bash
python run.py
```

## 📡 API エンドポイント

### ヘルスチェック
- `GET /health` - 基本ヘルスチェック
- `GET /health/detailed` - 詳細ヘルスチェック
- `GET /health/ready` - Readiness probe
- `GET /health/live` - Liveness probe

### SkillMap関連
- `POST /api/generate-skillmap` - SkillMapファイル生成（JSON形式）
- `POST /api/generate-html-profile` - インタラクティブHTMLプロフィール生成 ⭐ NEW
- `POST /api/parse-skillmap` - SkillMapファイル解析
- `POST /api/skillmap-info` - SkillMapデータ情報取得

### OCR関連
- `POST /api/ocr-code-from-image` - 画像からコード抽出
- `POST /api/ocr-text-from-image` - 画像から一般テキスト抽出
- `POST /api/predict-proficiency` - コード習熟度予測

## 🛠️ 開発

### ログレベル
- 開発環境: DEBUG
- 本番環境: INFO

### エラーハンドリング
各APIエンドポイントには適切なエラーハンドリングが実装されています：
- バリデーションエラー: 400 Bad Request
- リソース不足: 404 Not Found
- サーバーエラー: 500 Internal Server Error

### CORS設定
フロントエンドからのリクエストを許可するよう設定されています。

## 🔧 設定

### 環境別設定
- `development`: 開発環境（デバッグ有効）
- `production`: 本番環境（デバッグ無効）
- `testing`: テスト環境

### カスタマイズ可能な設定
- ホスト・ポート
- CORS設定
- ファイルサイズ制限
- OpenAI設定（モデル、温度）
- ログレベル

## 📝 使用例

### SkillMapファイル生成（JSON形式）
```bash
curl -X POST http://localhost:5100/api/generate-skillmap \
  -H "Content-Type: application/json" \
  -d '{"skills": ["Python", "JavaScript"], "level": 3}'
```

### インタラクティブHTMLプロフィール生成 ⭐ NEW
```bash
curl -X POST http://localhost:5100/api/generate-html-profile \
  -H "Content-Type: application/json" \
  -d '{
    "profile": {
      "name": "田中健太",
      "title": "フルスタックエンジニア",
      "email": "tanaka@example.com",
      "summary": "4年の経験を持つフルスタックエンジニア"
    },
    "skills": [
      {
        "name": "Python",
        "category": "programming",
        "level": 5,
        "years": 4,
        "tags": ["機械学習", "バックエンド"]
      }
    ],
    "experiences": [
      {
        "title": "長期インターン",
        "period": "2023/04 - 現在",
        "organization": "IT企業",
        "description": "フルスタック開発を担当",
        "tags": ["Python", "React"]
      }
    ]
  }'
```

### 画像からコード抽出
```bash
curl -X POST http://localhost:5100/api/ocr-code-from-image \
  -F "file=@code_image.png"
```

### 習熟度予測
```bash
curl -X POST http://localhost:5100/api/predict-proficiency \
  -H "Content-Type: application/json" \
  -d '{"code_text": "def hello_world():\n    print(\"Hello, World!\")"}'
```

## 🔒 セキュリティ

- セキュリティヘッダーの自動設定
- ファイルサイズ制限
- 入力バリデーション
- エラー情報の適切な制御

## 🧪 テスト

将来的にテストフレームワークを追加予定：
```bash
# pytest==7.4.0
# pytest-flask==1.3.0
```

## 📈 拡張性

この構造により、以下の拡張が容易になります：
- 新しいAPIエンドポイントの追加
- 新しいサービス層の実装
- データベース連携
- 認証・認可機能
- キャッシュ機能
- 非同期処理

## 🐛 トラブルシューティング

### よくある問題
1. **OpenAI API Key エラー**: `.env`ファイルに正しいAPIキーが設定されているか確認
2. **Tesseract エラー**: システムにTesseractがインストールされているか確認
3. **ポート競合**: 他のプロセスがポート5000を使用していないか確認

### ログの確認
アプリケーションログは標準出力に出力されます。詳細なデバッグ情報が必要な場合は、`DEBUG=true`を設定してください。
