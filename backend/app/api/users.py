from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID
from app.core.database import get_db
from app.models.user import User
from app.models.user_library import UserLibrary
from app.models.paper import Paper
from app.schemas.user_library import UserLibraryCreate, UserLibraryUpdate, UserLibraryResponse
from app.api.auth import get_current_user

router = APIRouter()


@router.get("/library", response_model=List[UserLibraryResponse])
async def get_library(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """マイライブラリ取得"""
    library_items = db.query(UserLibrary).filter(
        UserLibrary.user_id == current_user.id
    ).order_by(UserLibrary.saved_at.desc()).all()

    return library_items


@router.post("/library", response_model=UserLibraryResponse)
async def save_to_library(
    library_data: UserLibraryCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """論文をライブラリに保存"""
    # 論文の存在確認
    paper = db.query(Paper).filter(Paper.id == library_data.paper_id).first()
    if not paper:
        raise HTTPException(status_code=404, detail="Paper not found")

    # 既に保存済みかチェック
    existing = db.query(UserLibrary).filter(
        UserLibrary.user_id == current_user.id,
        UserLibrary.paper_id == library_data.paper_id,
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Paper already saved in library")

    # ライブラリに追加
    library_item = UserLibrary(
        user_id=current_user.id,
        paper_id=library_data.paper_id,
        folder=library_data.folder,
        tags=library_data.tags,
        memo=library_data.memo,
        is_favorite=library_data.is_favorite,
    )

    db.add(library_item)
    db.commit()
    db.refresh(library_item)

    return library_item


@router.put("/library/{library_id}", response_model=UserLibraryResponse)
async def update_library_item(
    library_id: UUID,
    update_data: UserLibraryUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """ライブラリ項目更新"""
    library_item = db.query(UserLibrary).filter(
        UserLibrary.id == library_id,
        UserLibrary.user_id == current_user.id,
    ).first()

    if not library_item:
        raise HTTPException(status_code=404, detail="Library item not found")

    # 更新
    update_dict = update_data.dict(exclude_unset=True)
    for field, value in update_dict.items():
        setattr(library_item, field, value)

    db.commit()
    db.refresh(library_item)

    return library_item


@router.delete("/library/{library_id}")
async def delete_library_item(
    library_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """ライブラリから削除"""
    library_item = db.query(UserLibrary).filter(
        UserLibrary.id == library_id,
        UserLibrary.user_id == current_user.id,
    ).first()

    if not library_item:
        raise HTTPException(status_code=404, detail="Library item not found")

    db.delete(library_item)
    db.commit()

    return {"message": "Successfully deleted from library"}
