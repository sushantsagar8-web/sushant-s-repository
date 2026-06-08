"""
User and Authentication Models
"""
import uuid
from datetime import datetime, timezone
from typing import Optional, List

from sqlalchemy import (
    String, Boolean, DateTime, Enum as SQLEnum,
    Index, Text, UniqueConstraint
)
from sqlalchemy.dialects.postgresql import UUID, CITEXT
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class User(Base, TimestampMixin):
    """Core user authentication model"""
    
    __tablename__ = "users"
    
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    firebase_uid: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    email: Mapped[str] = mapped_column(CITEXT, unique=True, nullable=False, index=True)
    phone: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    password_hash: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    role: Mapped[str] = mapped_column(
        SQLEnum('user', 'premium_user', 'admin', 'super_admin', name='user_role'),
        default='user'
    )
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    is_email_verified: Mapped[bool] = mapped_column(Boolean, default=False)
    is_phone_verified: Mapped[bool] = mapped_column(Boolean, default=False)
    last_login_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    deleted_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    profile: Mapped[Optional["UserProfile"]] = relationship(
        "UserProfile", back_populates="user", uselist=False, cascade="all, delete-orphan"
    )
    preferences: Mapped[Optional["UserPreferences"]] = relationship(
        "UserPreferences", back_populates="user", uselist=False, cascade="all, delete-orphan"
    )
    subscriptions: Mapped[List["UserSubscription"]] = relationship(
        "UserSubscription", back_populates="user", cascade="all, delete-orphan"
    )
    bookmarks: Mapped[List["Bookmark"]] = relationship(
        "Bookmark", back_populates="user", cascade="all, delete-orphan"
    )
    
    def __repr__(self) -> str:
        return f"<User(id={self.id}, email={self.email})>"


class UserProfile(Base, TimestampMixin):
    """Extended user profile information"""
    
    __tablename__ = "user_profiles"
    
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        unique=True,
        nullable=False,
        index=True
    )
    full_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    avatar_url: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    date_of_birth: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    gender: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    occupation: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    organization: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    city: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    state: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    country: Mapped[str] = mapped_column(String(100), default='India')
    bio: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="profile")
    
    __table_args__ = (
        Index('idx_user_profiles_user_id', 'user_id'),
    )


class UserPreferences(Base, TimestampMixin):
    """User app preferences and settings"""
    
    __tablename__ = "user_preferences"
    
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        unique=True,
        nullable=False,
        index=True
    )
    preferred_language: Mapped[str] = mapped_column(
        SQLEnum('en', 'hi', 'ta', 'te', 'bn', name='language'),
        default='en'
    )
    secondary_language: Mapped[Optional[str]] = mapped_column(
        SQLEnum('en', 'hi', 'ta', 'te', 'bn', name='language'),
        nullable=True
    )
    notifications_enabled: Mapped[bool] = mapped_column(Boolean, default=True)
    email_notifications: Mapped[bool] = mapped_column(Boolean, default=True)
    push_notifications: Mapped[bool] = mapped_column(Boolean, default=True)
    quiet_hours_start: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.strptime("22:00", "%H:%M").time())
    quiet_hours_end: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.strptime("07:00", "%H:%M").time())
    content_reading_level: Mapped[str] = mapped_column(String(20), default='student')
    auto_play_reels: Mapped[bool] = mapped_column(Boolean, default=True)
    data_saver_mode: Mapped[bool] = mapped_column(Boolean, default=False)
    
    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="preferences")
    
    __table_args__ = (
        Index('idx_user_preferences_user_id', 'user_id'),
    )


class UserInterest(Base, TimestampMixin):
    """User topic interests for personalization"""
    
    __tablename__ = "user_interests"
    
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), nullable=False, index=True)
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
    subcategory: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    follow_score: Mapped[int] = mapped_column(default=1)
    
    __table_args__ = (
        UniqueConstraint('user_id', 'category', 'subcategory', name='uq_user_interest'),
        Index('idx_user_interests_user_id', 'user_id'),
    )
