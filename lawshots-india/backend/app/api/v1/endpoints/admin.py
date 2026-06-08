"""
Admin API Endpoints
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.models.base import get_db

router = APIRouter()


@router.get("/dashboard")
async def get_dashboard_stats(
    db: Session = Depends(get_db)
):
    """Get admin dashboard statistics"""
    return {
        "total_users": 0,
        "active_users_today": 0,
        "articles_published_today": 0,
        "pending_reviews": 0,
        "total_views_today": 0,
        "new_subscriptions_today": 0
    }


@router.get("/users")
async def list_users(
    page: int = 1,
    limit: int = 20,
    role: str | None = None,
    db: Session = Depends(get_db)
):
    """List all users with filters"""
    return {"users": [], "pagination": {"page": page, "limit": limit, "total": 0}}


@router.get("/content/pending")
async def get_pending_content(
    page: int = 1,
    limit: int = 20,
    db: Session = Depends(get_db)
):
    """Get content pending review"""
    return {"articles": [], "pagination": {"page": page, "limit": limit, "total": 0}}


@router.post("/content/{id}/approve")
async def approve_content(
    id: str,
    notes: str | None = None,
    db: Session = Depends(get_db)
):
    """Approve content for publishing"""
    return {"message": "Content approved"}


@router.post("/content/{id}/reject")
async def reject_content(
    id: str,
    reason: str,
    db: Session = Depends(get_db)
):
    """Reject content"""
    return {"message": "Content rejected"}


@router.get("/analytics")
async def get_analytics(
    date_from: str,
    date_to: str,
    db: Session = Depends(get_db)
):
    """Get analytics data"""
    return {
        "views": [],
        "users": [],
        "engagement": [],
        "subscriptions": []
    }


@router.post("/notifications/broadcast")
async def broadcast_notification(
    title: str,
    body: str,
    target_audience: str = "all",
    category: str | None = None,
    db: Session = Depends(get_db)
):
    """Send push notification to users"""
    return {"message": "Notification broadcast initiated"}


@router.get("/sources")
async def list_sources(
    db: Session = Depends(get_db)
):
    """List all content sources"""
    return {"sources": []}


@router.post("/sources")
async def add_source(
    source_data: dict,
    db: Session = Depends(get_db)
):
    """Add new content source"""
    return {"message": "Source added"}
