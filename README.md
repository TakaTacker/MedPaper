# MedPaper - 美容医療論文・文献管理ツール

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## 概要

MedPaperは、美容医療分野の最新論文を自動収集・AI要約し、エビデンスベースの臨床判断を支援する文献管理プラットフォームです。

### 主な機能

- 📚 **論文自動収集**: PubMed APIから美容医療関連論文を自動収集
- 🤖 **AI要約**: Claude APIによる論文の日本語要約生成
- 🗂️ **論文管理**: マイライブラリでの論文整理・タグ付け
- 🔍 **高度な検索**: 施術別・年代別・キーワードでのフィルタリング
- 🌐 **日本語翻訳**: タイトル・アブストラクトの自動翻訳
- 👥 **コラボレーション**: 論文の共有・コメント機能

## 技術スタック

### フロントエンド
- **Next.js 14.x** - Reactフレームワーク
- **TypeScript 5.x** - 型安全性
- **Tailwind CSS 3.x** - スタイリング
- **React Query 5.x** - データフェッチング

### バックエンド
- **Python 3.11** - 論文収集・AI処理
- **FastAPI 0.109** - RESTful API
- **Celery 5.x** - 非同期タスク
- **Redis 7.x** - キャッシュ・タスクキュー

### データベース
- **PostgreSQL** - メインDB
- **Supabase** - 認証・DBホスティング

### 外部API
- **Claude API** - 論文要約・翻訳
- **PubMed API** - 論文検索・取得

## プロジェクト構造

```
MedPaper/
├── frontend/              # Next.jsフロントエンド
│   ├── src/
│   │   ├── app/          # App Router
│   │   ├── components/   # Reactコンポーネント
│   │   ├── lib/          # ユーティリティ
│   │   └── types/        # TypeScript型定義
│   ├── public/           # 静的ファイル
│   └── package.json
├── backend/              # FastAPIバックエンド
│   ├── app/
│   │   ├── api/         # APIエンドポイント
│   │   ├── models/      # データモデル
│   │   ├── services/    # ビジネスロジック
│   │   ├── core/        # 設定・共通処理
│   │   └── tasks/       # Celeryタスク
│   ├── requirements.txt
│   └── main.py
├── docs/                # ドキュメント
├── .env.example         # 環境変数テンプレート
└── README.md
```

## セットアップ

### 前提条件

- Node.js 18.x以上
- Python 3.11以上
- PostgreSQL 15以上
- Redis 7.x以上

### 環境変数

`.env`ファイルを作成し、以下を設定：

```bash
# Supabase
NEXT_PUBLIC_SUPABASE_URL=your_supabase_url
NEXT_PUBLIC_SUPABASE_ANON_KEY=your_supabase_anon_key
SUPABASE_SERVICE_ROLE_KEY=your_service_role_key

# Claude API
ANTHROPIC_API_KEY=your_anthropic_api_key

# PubMed API
PUBMED_API_KEY=your_pubmed_api_key
PUBMED_EMAIL=your_email

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/medpaper

# Redis
REDIS_URL=redis://localhost:6379
```

### フロントエンド

```bash
cd frontend
npm install
npm run dev
```

http://localhost:3000 でアクセス可能

### バックエンド

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

http://localhost:8000 でアクセス可能
API ドキュメント: http://localhost:8000/docs

### Celeryワーカー

```bash
cd backend
celery -A app.tasks.worker worker --loglevel=info
```

## 開発フェーズ

### Phase 1: 基盤構築 ✅
- [x] プロジェクト構造作成
- [x] Next.js + FastAPIセットアップ
- [x] Supabase環境構築
- [x] PubMed API連携テスト

### Phase 2: 論文収集・要約機能（進行中）
- [ ] 論文自動収集バッチ実装
- [ ] Claude API統合
- [ ] 要約生成ロジック実装

### Phase 3: フロントエンド開発
- [ ] トップページ実装
- [ ] 論文詳細ページ実装
- [ ] 検索・フィルタリング機能
- [ ] マイライブラリ機能

### Phase 4: テスト・改善
- [ ] ユニットテスト
- [ ] ベータテスト
- [ ] パフォーマンス最適化

### Phase 5: リリース準備
- [ ] 決済統合（Stripe）
- [ ] ランディングページ
- [ ] SEO対策

## API エンドポイント

### 論文関連
- `GET /api/papers` - 論文一覧取得
- `GET /api/papers/{paper_id}` - 論文詳細取得
- `POST /api/papers/search` - 論文検索
- `POST /api/papers/{paper_id}/summarize` - AI要約生成

### ユーザー関連
- `POST /api/auth/signup` - ユーザー登録
- `POST /api/auth/login` - ログイン
- `GET /api/users/library` - マイライブラリ取得
- `POST /api/users/library` - 論文を保存

## データベーススキーマ

### papers テーブル
```sql
CREATE TABLE papers (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    pubmed_id VARCHAR UNIQUE,
    doi VARCHAR,
    title_en TEXT NOT NULL,
    title_ja TEXT,
    authors TEXT,
    journal VARCHAR,
    publication_date DATE,
    abstract_en TEXT,
    abstract_ja TEXT,
    summary_ja TEXT,
    keywords TEXT[],
    category VARCHAR,
    url VARCHAR,
    citation_count INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);
```

### users テーブル
```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR UNIQUE NOT NULL,
    password_hash VARCHAR NOT NULL,
    name VARCHAR,
    speciality VARCHAR,
    plan VARCHAR DEFAULT 'free',
    created_at TIMESTAMP DEFAULT NOW()
);
```

### user_library テーブル
```sql
CREATE TABLE user_library (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    paper_id UUID REFERENCES papers(id) ON DELETE CASCADE,
    folder VARCHAR,
    tags TEXT[],
    memo TEXT,
    is_favorite BOOLEAN DEFAULT FALSE,
    saved_at TIMESTAMP DEFAULT NOW(),
    UNIQUE(user_id, paper_id)
);
```

## 貢献

プルリクエストを歓迎します。大きな変更の場合は、まずissueを開いて変更内容を議論してください。

## ライセンス

MIT License

## 開発者

- **Takahiro** - 技術開発
- **美容外科医パートナー** - 医療監修

## サポート

問題が発生した場合は、GitHubのIssuesで報告してください。

---

**Version**: 1.0.0
**Last Updated**: 2026-01-11
