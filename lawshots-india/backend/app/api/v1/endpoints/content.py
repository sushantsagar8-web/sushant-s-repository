"""
Content API Endpoints
"""
from typing import List, Optional
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.models.base import get_db
from app.models.article import Article

router = APIRouter()


@router.get("/feed")
async def get_content_feed(
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=50),
    category: Optional[str] = None,
    language: Optional[str] = "en",
    db: Session = Depends(get_db)
):
    """
    Get paginated content feed with optional filters
    """
    offset = (page - 1) * limit
    
    query = db.query(Article).filter(
        Article.status == "published",
        Article.deleted_at.is_(None)
    )
    
    if category:
        query = query.filter(Article.primary_category == category)
    
    if language:
        query = query.filter(Article.language == language)
    
    # Order by published date (newest first)
    query = query.order_by(Article.published_at.desc())
    
    articles = query.offset(offset).limit(limit).all()
    total = query.count()
    
    return {
        "articles": [
            {
                "id": str(article.id),
                "title": article.title,
                "summary_60": article.summary_60,
                "primary_category": article.primary_category,
                "court_name": article.court_name,
                "source_url": article.source_url,
                "published_at": article.published_at.isoformat() if article.published_at else None,
                "view_count": article.view_count,
                "language": article.language,
            }
            for article in articles
        ],
        "pagination": {
            "page": page,
            "limit": limit,
            "total": total,
            "pages": (total + limit - 1) // limit
        }
    }


@router.get("/{article_id}")
async def get_article_detail(
    article_id: str,
    db: Session = Depends(get_db)
):
    """
    Get detailed view of a single article
    """
    article = db.query(Article).filter(
        Article.id == article_id,
        Article.status == "published",
        Article.deleted_at.is_(None)
    ).first()
    
    if not article:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Article not found"
        )
    
    # Increment view count
    article.view_count += 1
    db.commit()
    
    return {
        "id": str(article.id),
        "title": article.title,
        "summary_30": article.summary_30,
        "summary_60": article.summary_60,
        "summary_120": article.summary_120,
        "full_content": article.full_content,
        "primary_category": article.primary_category,
        "tags": article.tags,
        "court_name": article.court_name,
        "bench_strength": article.bench_strength,
        "judge_names": article.judge_names,
        "case_number": article.case_number,
        "case_name": article.case_name,
        "statutes_involved": article.statutes_involved,
        "source_url": article.source_url,
        "source_published_at": article.source_published_at.isoformat() if article.source_published_at else None,
        "language": article.language,
        "thumbnail_url": article.thumbnail_url,
        "image_urls": article.image_urls,
        "video_url": article.video_url,
        "audio_url": article.audio_url,
        "view_count": article.view_count,
        "share_count": article.share_count,
        "bookmark_count": article.bookmark_count,
        "published_at": article.published_at.isoformat() if article.published_at else None,
    }


@router.get("/trending")
async def get_trending_articles(
    limit: int = Query(10, ge=1, le=50),
    db: Session = Depends(get_db)
):
    """
    Get trending articles based on views, shares, and bookmarks
    """
    twenty_four_hours_ago = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
    
    articles = db.query(Article).filter(
        Article.status == "published",
        Article.published_at >= twenty_four_hours_ago,
        Article.deleted_at.is_(None)
    ).order_by(
        Article.view_count * 1 + 
        Article.share_count * 5 + 
        Article.bookmark_count * 3
    ).desc().limit(limit).all()
    
    return {
        "articles": [
            {
                "id": str(article.id),
                "title": article.title,
                "summary_60": article.summary_60,
                "primary_category": article.primary_category,
                "published_at": article.published_at.isoformat() if article.published_at else None,
                "trend_score": article.view_count + article.share_count * 5 + article.bookmark_count * 3,
            }
            for article in articles
        ]
    }


@router.get("/category/{category}")
async def get_articles_by_category(
    category: str,
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=50),
    db: Session = Depends(get_db)
):
    """
    Get articles filtered by category
    """
    offset = (page - 1) * limit
    
    articles = db.query(Article).filter(
        Article.status == "published",
        Article.primary_category == category,
        Article.deleted_at.is_(None)
    ).order_by(
        Article.published_at.desc()
    ).offset(offset).limit(limit).all()
    
    total = db.query(Article).filter(
        Article.status == "published",
        Article.primary_category == category,
        Article.deleted_at.is_(None)
    ).count()
    
    return {
        "articles": [
            {
                "id": str(article.id),
                "title": article.title,
                "summary_60": article.summary_60,
                "primary_category": article.primary_category,
                "published_at": article.published_at.isoformat() if article.published_at else None,
            }
            for article in articles
        ],
        "pagination": {
            "page": page,
            "limit": limit,
            "total": total,
            "pages": (total + limit - 1) // limit
        }
    }


@router.post("/{article_id}/share")
async def share_article(
    article_id: str,
    db: Session = Depends(get_db)
):
    """
    Track article share
    """
    article = db.query(Article).filter(Article.id == article_id).first()
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")
    
    article.share_count += 1
    db.commit()
    
    return {"message": "Share tracked", "share_count": article.share_count}
