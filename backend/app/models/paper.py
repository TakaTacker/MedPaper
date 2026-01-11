from sqlalchemy import Column, String, Text, Integer, DateTime, ARRAY, Date
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid
from app.core.database import Base


class Paper(Base):
    __tablename__ = "papers"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    pubmed_id = Column(String, unique=True, index=True)
    doi = Column(String, unique=True, index=True, nullable=True)
    title_en = Column(Text, nullable=False)
    title_ja = Column(Text, nullable=True)
    authors = Column(Text, nullable=True)
    journal = Column(String, nullable=True)
    publication_date = Column(Date, nullable=True, index=True)
    abstract_en = Column(Text, nullable=True)
    abstract_ja = Column(Text, nullable=True)
    summary_ja = Column(Text, nullable=True)
    keywords = Column(ARRAY(String), nullable=True)
    category = Column(String, nullable=True, index=True)
    url = Column(String, nullable=True)
    citation_count = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    def __repr__(self):
        return f"<Paper(id={self.id}, title={self.title_en[:50]})>"
