# SkillMap Visualizer

.skillmap ファイル形式を用いて、ユーザーの技術スキルや成果物を可視化するWebアプリケーションです。

## 機能

- **スキルマップ生成**: フォーム入力から.skillmapファイルを生成・ダウンロード
- **スキルマップ解析**: .skillmapファイルをドラッグ&ドロップで解析
- **スキル可視化**: スキル習熟度をグラフで可視化
- **プロジェクト表示**: 成果物の一覧表示

## 技術スタック

- **フロントエンド**: React + TypeScript + TailwindCSS
- **バックエンド**: Python (Flask)
- **チャート**: Recharts

## セットアップと実行方法

### 1. バックエンド（Python Flask）の起動

```bash
# 依存関係のインストール
pip install -r requirements.txt

# サーバーの起動
python app.py
```

バックエンドサーバーは `http://localhost:5000` で起動します。

### 2. フロントエンド（React）の起動

```bash
# フロントエンドディレクトリに移動
cd frontend

# 依存関係のインストール（初回のみ）
npm install

# 開発サーバーの起動
npm start
```

フロントエンドアプリケーションは `http://localhost:3000` で起動します。

**注意**: ターミナルでエラーが発生する場合は、以下の手順で修正してください：

1. `frontend` ディレクトリ内で `npm install` を実行
2. 依存関係の競合がある場合は `npm install --legacy-peer-deps` を試してください
3. それでも問題が解決しない場合は、`node_modules` フォルダを削除してから `npm install` を再実行してください

## 使用方法

### 1. スキルマップファイルの生成

1. アプリケーションを開く
2. 「スキル入力」タブを選択
3. ユーザー情報、スキル情報、プロジェクト情報を入力
4. 「スキルマップファイルを生成」ボタンをクリック
5. .skillmapファイルがダウンロードされます

### 2. スキルマップファイルの解析と可視化

1. 「ファイル解析」タブを選択
2. .skillmapファイルをドラッグ&ドロップまたはファイル選択
3. スキル情報が自動的に可視化されます

## .skillmap ファイル形式

```json
{
  "userInfo": {
    "name": "Taro Yamada",
    "title": "Web Developer",
    "summary": "バックエンド開発が得意なデベロッパーです。"
  },
  "skills": [
    {
      "name": "Python",
      "category": "Programming Language",
      "proficiency": 5
    }
  ],
  "projects": [
    {
      "name": "プロジェクト名",
      "description": "プロジェクトの説明",
      "technologiesUsed": ["Python", "React"]
    }
  ]
}
```

## API エンドポイント

### POST /api/generate-skillmap
- スキルマップファイルを生成
- リクエスト: JSON形式のスキルデータ
- レスポンス: .skillmapファイル（ダウンロード）

### POST /api/parse-skillmap
- スキルマップファイルを解析
- リクエスト: multipart/form-data（.skillmapファイル）
- レスポンス: JSON形式の解析済みデータ

## 開発

### フロントエンドの開発
```bash
cd frontend
npm start
```

### バックエンドの開発
```bash
python app.py
```

### ビルド
```bash
cd frontend
npm run build
```

## トラブルシューティング

- バックエンドサーバーが起動しない場合: `pip install -r requirements.txt` を実行
- フロントエンドが起動しない場合: `cd frontend && npm install` を実行
- CORSエラーが発生する場合: バックエンドサーバーが起動していることを確認

## ライセンス

MIT License
