from sqlalchemy import Column, String, Text, Boolean, DateTime, ARRAY, ForeignKey, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid
from app.core.database import Base


class UserLibrary(Base):
    __tablename__ = "user_library"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    paper_id = Column(UUID(as_uuid=True), ForeignKey("papers.id", ondelete="CASCADE"), nullable=False)
    folder = Column(String, nullable=True)
    tags = Column(ARRAY(String), nullable=True)
    memo = Column(Text, nullable=True)
    is_favorite = Column(Boolean, default=False)
    saved_at = Column(DateTime(timezone=True), server_default=func.now())

    # リレーション
    # user = relationship("User")
    # paper = relationship("Paper")

    # ユニーク制約
    __table_args__ = (
        UniqueConstraint('user_id', 'paper_id', name='unique_user_paper'),
    )

    def __repr__(self):
        return f"<UserLibrary(user_id={self.user_id}, paper_id={self.paper_id})>"
