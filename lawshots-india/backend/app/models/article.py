"""
Article and Content Models
"""
import uuid
from datetime import datetime, timezone
from typing import Optional, List

from sqlalchemy import (
    String, Boolean, DateTime, Enum as SQLEnum, Integer, Text,
    Index, ForeignKey, UniqueConstraint
)
from sqlalchemy.dialects.postgresql import UUID, ARRAY, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class Article(Base, TimestampMixin):
    """Main content table for legal news and summaries"""
    
    __tablename__ = "articles"
    
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    title: Mapped[str] = mapped_column(String(500), nullable=False)
    slug: Mapped[str] = mapped_column(String(500), unique=True, nullable=False, index=True)
    summary_30: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    summary_60: Mapped[str] = mapped_column(String(500), nullable=False)
    summary_120: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    full_content: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    original_text: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    article_type: Mapped[str] = mapped_column(
        SQLEnum('judgment', 'order', 'news', 'legislative', 'analysis', name='article_type'),
        default='news'
    )
    status: Mapped[str] = mapped_column(
        SQLEnum('draft', 'pending_review', 'published', 'archived', 'rejected', name='article_status'),
        default='pending_review',
        index=True
    )
    verification_status: Mapped[str] = mapped_column(
        SQLEnum('verified', 'unverified', 'disputed', 'developing', name='verification_status'),
        default='unverified',
        index=True
    )
    
    # Categorization
    primary_category: Mapped[str] = mapped_column(
        SQLEnum(
            'supreme_court', 'high_court', 'constitutional', 'criminal',
            'civil', 'corporate', 'taxation', 'arbitration', 'technology_law',
            'data_privacy', 'environment', 'international',
            name='category'
        ),
        nullable=False,
        index=True
    )
    tags: Mapped[Optional[List[str]]] = mapped_column(ARRAY(String(100)), nullable=True)
    
    # Court/Authority details
    court_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    bench_strength: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    judge_names: Mapped[Optional[List[str]]] = mapped_column(ARRAY(String(255)), nullable=True)
    case_number: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    case_name: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    statutes_involved: Mapped[Optional[List[str]]] = mapped_column(ARRAY(String(255)), nullable=True)
    
    # Source attribution
    source_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey('sources.id'),
        nullable=True,
        index=True
    )
    source_url: Mapped[str] = mapped_column(Text, nullable=False)
    source_published_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    
    # Language
    language: Mapped[str] = mapped_column(
        SQLEnum('en', 'hi', 'ta', 'te', 'bn', name='language'),
        default='en',
        index=True
    )
    translated_from: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey('articles.id'),
        nullable=True
    )
    
    # Media
    thumbnail_url: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    image_urls: Mapped[Optional[List[str]]] = mapped_column(ARRAY(Text), nullable=True)
    video_url: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    audio_url: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Metadata
    view_count: Mapped[int] = mapped_column(Integer, default=0)
    share_count: Mapped[int] = mapped_column(Integer, default=0)
    bookmark_count: Mapped[int] = mapped_column(Integer, default=0)
    average_read_time_seconds: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    
    # Publishing
    published_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), index=True)
    archived_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    
    # AI Processing
    ai_model_used: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    processing_metadata: Mapped[Optional[dict]] = mapped_column(JSONB, default=dict)
    
    # Audit
    created_by: Mapped[Optional[uuid.UUID]] = mapped_column(UUID(as_uuid=True), ForeignKey('users.id'), nullable=True)
    reviewed_by: Mapped[Optional[uuid.UUID]] = mapped_column(UUID(as_uuid=True), ForeignKey('users.id'), nullable=True)
    approved_by: Mapped[Optional[uuid.UUID]] = mapped_column(UUID(as_uuid=True), ForeignKey('users.id'), nullable=True)
    deleted_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    source: Mapped[Optional["Source"]] = relationship("Source", back_populates="articles")
    versions: Mapped[List["ArticleVersion"]] = relationship(
        "ArticleVersion", back_populates="article", cascade="all, delete-orphan"
    )
    categories: Mapped[List["ArticleCategory"]] = relationship(
        "ArticleCategory", back_populates="article", cascade="all, delete-orphan"
    )
    interactions: Mapped[List["ArticleInteraction"]] = relationship(
        "ArticleInteraction", back_populates="article", cascade="all, delete-orphan"
    )
    bookmarks: Mapped[List["Bookmark"]] = relationship(
        "Bookmark", back_populates="article", cascade="all, delete-orphan"
    )
    
    def __repr__(self) -> str:
        return f"<Article(id={self.id}, title='{self.title[:50]}')>"


class ArticleVersion(Base, TimestampMixin):
    """Version history for articles"""
    
    __tablename__ = "article_versions"
    
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    article_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey('articles.id', ondelete='CASCADE'),
        nullable=False,
        index=True
    )
    version_number: Mapped[int] = mapped_column(Integer, nullable=False, index=True)
    title: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    summary_60: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    summary_120: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    changes_made: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    changed_by: Mapped[Optional[uuid.UUID]] = mapped_column(UUID(as_uuid=True), ForeignKey('users.id'), nullable=True)
    
    # Relationships
    article: Mapped["Article"] = relationship("Article", back_populates="versions")


class ArticleCategory(Base, TimestampMixin):
    """Article category assignments with confidence scores"""
    
    __tablename__ = "article_categories"
    
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    article_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey('articles.id', ondelete='CASCADE'),
        nullable=False,
        index=True
    )
    category: Mapped[str] = mapped_column(
        SQLEnum(
            'supreme_court', 'high_court', 'constitutional', 'criminal',
            'civil', 'corporate', 'taxation', 'arbitration', 'technology_law',
            'data_privacy', 'environment', 'international',
            name='category'
        ),
        nullable=False,
        index=True
    )
    confidence_score: Mapped[float] = mapped_column(default=1.0)
    is_primary: Mapped[bool] = mapped_column(Boolean, default=False)
    
    # Relationships
    article: Mapped["Article"] = relationship("Article", back_populates="categories")
    
    __table_args__ = (
        UniqueConstraint('article_id', 'category', name='uq_article_category'),
    )


class ArticleInteraction(Base, TimestampMixin):
    """User interactions with articles"""
    
    __tablename__ = "article_interactions"
    
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    article_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey('articles.id', ondelete='CASCADE'),
        nullable=False,
        index=True
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey('users.id', ondelete='CASCADE'),
        nullable=False,
        index=True
    )
    interaction_type: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    duration_seconds: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    scroll_depth: Mapped[Optional[float]] = mapped_column(nullable=True)
    device_type: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    
    # Relationships
    article: Mapped["Article"] = relationship("Article", back_populates="interactions")
    
    __table_args__ = (
        UniqueConstraint('article_id', 'user_id', 'interaction_type', 'created_at', name='uq_interaction'),
        Index('idx_article_interactions_created_at', 'created_at'),
    )
