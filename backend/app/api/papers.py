from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_, and_, extract
from typing import List, Optional
from uuid import UUID
from app.core.database import get_db
from app.models.paper import Paper
from app.schemas.paper import PaperResponse, PaperCreate, PaperUpdate, PaperSearchRequest
from app.schemas.common import PaginatedResponse
from app.services.pubmed import PubMedService
from app.services.claude import ClaudeService
import math

router = APIRouter()


@router.get("", response_model=PaginatedResponse[PaperResponse])
async def list_papers(
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
    category: Optional[str] = None,
    db: Session = Depends(get_db),
):
    """論文一覧取得"""
    query = db.query(Paper)

    # カテゴリフィルター
    if category:
        query = query.filter(Paper.category == category)

    # 総数取得
    total = query.count()

    # ページネーション
    papers = query.order_by(Paper.publication_date.desc()) \
        .offset((page - 1) * per_page) \
        .limit(per_page) \
        .all()

    return PaginatedResponse(
        data=papers,
        total=total,
        page=page,
        per_page=per_page,
        total_pages=math.ceil(total / per_page),
    )


@router.get("/{paper_id}", response_model=PaperResponse)
async def get_paper(
    paper_id: UUID,
    db: Session = Depends(get_db),
):
    """論文詳細取得"""
    paper = db.query(Paper).filter(Paper.id == paper_id).first()
    if not paper:
        raise HTTPException(status_code=404, detail="Paper not found")
    return paper


@router.post("/search", response_model=PaginatedResponse[PaperResponse])
async def search_papers(
    request: PaperSearchRequest,
    db: Session = Depends(get_db),
):
    """論文検索"""
    query = db.query(Paper)

    # キーワード検索
    if request.keyword:
        keyword_filter = or_(
            Paper.title_en.ilike(f"%{request.keyword}%"),
            Paper.title_ja.ilike(f"%{request.keyword}%"),
            Paper.abstract_en.ilike(f"%{request.keyword}%"),
            Paper.abstract_ja.ilike(f"%{request.keyword}%"),
            Paper.summary_ja.ilike(f"%{request.keyword}%"),
        )
        query = query.filter(keyword_filter)

    # カテゴリフィルター
    if request.categories:
        query = query.filter(Paper.category.in_(request.categories))

    # 年代フィルター
    if request.year_from:
        query = query.filter(extract('year', Paper.publication_date) >= request.year_from)
    if request.year_to:
        query = query.filter(extract('year', Paper.publication_date) <= request.year_to)

    # 雑誌フィルター
    if request.journals:
        query = query.filter(Paper.journal.in_(request.journals))

    # ソート
    if request.sort_by == "date":
        query = query.order_by(Paper.publication_date.desc())
    elif request.sort_by == "citation":
        query = query.order_by(Paper.citation_count.desc())
    else:  # relevance
        query = query.order_by(Paper.created_at.desc())

    # 総数取得
    total = query.count()

    # ページネーション
    papers = query.offset((request.page - 1) * request.per_page) \
        .limit(request.per_page) \
        .all()

    return PaginatedResponse(
        data=papers,
        total=total,
        page=request.page,
        per_page=request.per_page,
        total_pages=math.ceil(total / request.per_page),
    )


@router.post("/{paper_id}/summarize")
async def summarize_paper(
    paper_id: UUID,
    regenerate: bool = False,
    db: Session = Depends(get_db),
):
    """AI要約生成"""
    paper = db.query(Paper).filter(Paper.id == paper_id).first()
    if not paper:
        raise HTTPException(status_code=404, detail="Paper not found")

    # 既に要約があり、再生成不要の場合はそれを返す
    if paper.summary_ja and not regenerate:
        return {
            "paper_id": str(paper.id),
            "summary_ja": paper.summary_ja,
            "generated_at": paper.updated_at,
        }

    # Claude APIで要約生成
    claude_service = ClaudeService()
    try:
        summary = await claude_service.summarize_paper(
            title=paper.title_en,
            abstract=paper.abstract_en or "",
        )

        # 要約を保存
        paper.summary_ja = summary
        db.commit()
        db.refresh(paper)

        return {
            "paper_id": str(paper.id),
            "summary_ja": summary,
            "generated_at": paper.updated_at,
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate summary: {str(e)}")


@router.post("/fetch-from-pubmed")
async def fetch_from_pubmed(
    category: str,
    max_results: int = 50,
    days_back: int = 30,
    db: Session = Depends(get_db),
):
    """PubMedから論文を取得して保存"""
    pubmed_service = PubMedService()
    claude_service = ClaudeService()

    try:
        # PubMedから論文取得
        papers_data = await pubmed_service.search_by_category(
            category=category,
            max_results=max_results,
            days_back=days_back,
        )

        saved_count = 0
        for paper_data in papers_data:
            # 既存チェック（PubMed IDで重複確認）
            existing = db.query(Paper).filter(
                Paper.pubmed_id == paper_data["pubmed_id"]
            ).first()

            if existing:
                continue

            # 日本語翻訳を生成
            title_ja = await claude_service.translate_to_japanese(
                paper_data["title_en"],
                context="title",
            )

            # 論文を保存
            paper = Paper(
                pubmed_id=paper_data["pubmed_id"],
                doi=paper_data.get("doi"),
                title_en=paper_data["title_en"],
                title_ja=title_ja,
                authors=paper_data.get("authors"),
                journal=paper_data.get("journal"),
                publication_date=paper_data.get("publication_date"),
                abstract_en=paper_data.get("abstract_en"),
                keywords=paper_data.get("keywords", []),
                category=paper_data.get("category"),
                url=paper_data.get("url"),
            )

            db.add(paper)
            saved_count += 1

        db.commit()

        return {
            "message": f"Successfully fetched and saved {saved_count} papers",
            "category": category,
            "saved_count": saved_count,
        }

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to fetch papers: {str(e)}")
