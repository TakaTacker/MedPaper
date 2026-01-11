-- MedPaper Database Schema
-- Version: 1.0.0
-- Date: 2026-01-11

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Papers table
CREATE TABLE IF NOT EXISTS papers (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    pubmed_id VARCHAR UNIQUE,
    doi VARCHAR UNIQUE,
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
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes for papers
CREATE INDEX IF NOT EXISTS idx_papers_pubmed_id ON papers(pubmed_id);
CREATE INDEX IF NOT EXISTS idx_papers_doi ON papers(doi);
CREATE INDEX IF NOT EXISTS idx_papers_category ON papers(category);
CREATE INDEX IF NOT EXISTS idx_papers_publication_date ON papers(publication_date);

-- Users table
CREATE TABLE IF NOT EXISTS users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR UNIQUE NOT NULL,
    password_hash VARCHAR NOT NULL,
    name VARCHAR,
    speciality VARCHAR,
    plan VARCHAR DEFAULT 'free',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes for users
CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);

-- User library table
CREATE TABLE IF NOT EXISTS user_library (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    paper_id UUID NOT NULL REFERENCES papers(id) ON DELETE CASCADE,
    folder VARCHAR,
    tags TEXT[],
    memo TEXT,
    is_favorite BOOLEAN DEFAULT FALSE,
    saved_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    UNIQUE(user_id, paper_id)
);

-- Indexes for user_library
CREATE INDEX IF NOT EXISTS idx_user_library_user_id ON user_library(user_id);
CREATE INDEX IF NOT EXISTS idx_user_library_paper_id ON user_library(paper_id);
CREATE INDEX IF NOT EXISTS idx_user_library_saved_at ON user_library(saved_at);

-- Function to update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Trigger for papers updated_at
CREATE TRIGGER update_papers_updated_at BEFORE UPDATE ON papers
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Comments
COMMENT ON TABLE papers IS '論文テーブル';
COMMENT ON TABLE users IS 'ユーザーテーブル';
COMMENT ON TABLE user_library IS 'マイライブラリテーブル';
