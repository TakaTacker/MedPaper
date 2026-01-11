# MedPaper セットアップガイド

このドキュメントでは、MedPaperの開発環境のセットアップ手順を説明します。

## 前提条件

以下のソフトウェアがインストールされていることを確認してください。

- **Node.js** 18.x以上
- **Python** 3.11以上
- **PostgreSQL** 15以上
- **Redis** 7.x以上
- **Git**

## 1. リポジトリのクローン

```bash
git clone https://github.com/yourusername/MedPaper.git
cd MedPaper
```

## 2. データベースのセットアップ

### PostgreSQLデータベースの作成

```bash
# PostgreSQLに接続
psql -U postgres

# データベースを作成
CREATE DATABASE medpaper;

# ユーザーを作成（任意）
CREATE USER medpaper_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE medpaper TO medpaper_user;

# 終了
\q
```

### スキーマの適用

```bash
# スキーマSQLを実行
psql -U postgres -d medpaper -f backend/migrations/001_initial_schema.sql
```

### Supabaseを使用する場合

1. [Supabase](https://supabase.com/)でプロジェクトを作成
2. SQL Editorで `backend/migrations/001_initial_schema.sql` を実行
3. Settings > API から接続情報を取得

## 3. 環境変数の設定

ルートディレクトリに `.env` ファイルを作成します。

```bash
cp .env.example .env
```

`.env` ファイルを編集して、以下の値を設定：

```bash
# Supabase（Supabaseを使用する場合）
NEXT_PUBLIC_SUPABASE_URL=https://xxxxx.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=eyJhbGc...
SUPABASE_SERVICE_ROLE_KEY=eyJhbGc...

# Claude API
ANTHROPIC_API_KEY=sk-ant-xxxxx

# PubMed API
PUBMED_API_KEY=your_api_key  # 任意（レート制限緩和）
PUBMED_EMAIL=your_email@example.com

# Database（ローカルPostgreSQLを使用する場合）
DATABASE_URL=postgresql://medpaper_user:your_password@localhost:5432/medpaper

# Redis
REDIS_URL=redis://localhost:6379

# Security（本番環境では変更必須）
SECRET_KEY=change_this_to_random_secret_key
JWT_SECRET=change_this_to_random_jwt_secret
```

### APIキーの取得方法

#### Claude API (Anthropic)
1. [Anthropic Console](https://console.anthropic.com/)にアクセス
2. API Keysセクションで新しいキーを作成
3. `ANTHROPIC_API_KEY` に設定

#### PubMed API
1. [NCBI Account](https://www.ncbi.nlm.nih.gov/account/)を作成
2. Settings > API Key Managementでキーを生成（任意）
3. `PUBMED_EMAIL` にメールアドレスを設定（必須）
4. `PUBMED_API_KEY` にキーを設定（任意、レート制限緩和）

## 4. バックエンドのセットアップ

```bash
cd backend

# 仮想環境を作成
python -m venv venv

# 仮想環境を有効化
# macOS/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# 依存パッケージをインストール
pip install -r requirements.txt

# サーバーを起動
uvicorn app.main:app --reload
```

サーバーは http://localhost:8000 で起動します。
API ドキュメント: http://localhost:8000/docs

## 5. フロントエンドのセットアップ

新しいターミナルウィンドウで：

```bash
cd frontend

# 依存パッケージをインストール
npm install

# 開発サーバーを起動
npm run dev
```

フロントエンドは http://localhost:3000 で起動します。

## 6. Redisの起動

### Dockerを使用する場合

```bash
docker run -d -p 6379:6379 redis:7-alpine
```

### ローカルにインストールする場合

```bash
# macOS (Homebrew)
brew install redis
brew services start redis

# Ubuntu
sudo apt-get install redis-server
sudo systemctl start redis
```

## 7. Celeryワーカーの起動（オプション）

論文の自動収集タスクを実行する場合：

```bash
cd backend

# Celeryワーカーを起動
celery -A app.tasks.worker worker --loglevel=info
```

## 8. 動作確認

### バックエンドのヘルスチェック

```bash
curl http://localhost:8000/health
```

レスポンス例：
```json
{"status": "healthy"}
```

### フロントエンドの確認

ブラウザで http://localhost:3000 にアクセスし、トップページが表示されることを確認。

## 9. 初期データの投入（オプション）

PubMedから論文を取得してデータベースに投入：

```bash
# APIエンドポイントを叩く
curl -X POST "http://localhost:8000/api/papers/fetch-from-pubmed?category=eyelid&max_results=10&days_back=30"
```

## トラブルシューティング

### データベース接続エラー

```bash
# PostgreSQLが起動しているか確認
pg_isready

# 接続テスト
psql -U postgres -d medpaper -c "SELECT 1;"
```

### Pythonパッケージのインストールエラー

```bash
# pipを最新にアップデート
pip install --upgrade pip

# 個別にインストールを試す
pip install fastapi uvicorn sqlalchemy
```

### Nodeモジュールのエラー

```bash
# node_modulesを削除して再インストール
rm -rf node_modules package-lock.json
npm install
```

### Redisに接続できない

```bash
# Redisが起動しているか確認
redis-cli ping
# 正常なら "PONG" が返ってくる
```

## 次のステップ

- [API ドキュメント](http://localhost:8000/docs)を確認
- `docs/API.md` で詳細なAPI仕様を確認
- テストデータを投入して動作を確認
- フロントエンドのページを追加実装

## サポート

問題が発生した場合は、GitHubのIssuesで報告してください。
