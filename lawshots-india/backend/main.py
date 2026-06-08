"""
LawShots India - Main FastAPI Application
"""
import sentry_sdk
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.api.v1.endpoints import auth, content, search, bookmarks, notifications, feed, admin


def create_application() -> FastAPI:
    """Create and configure FastAPI application"""
    
    # Initialize Sentry for error tracking
    if settings.SENTRY_DSN:
        sentry_sdk.init(
            dsn=settings.SENTRY_DSN,
            environment=settings.SENTRY_ENVIRONMENT,
            traces_sample_rate=0.1,
        )
    
    application = FastAPI(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        description="AI-powered legal news and current affairs platform for India",
        docs_url="/docs" if settings.DEBUG else None,
        redoc_url="/redoc" if settings.DEBUG else None,
        openapi_url="/openapi.json" if settings.DEBUG else None,
    )
    
    # Configure CORS
    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=settings.CORS_ALLOW_CREDENTIALS,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Include API routers
    application.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
    application.include_router(content.router, prefix="/api/v1/content", tags=["Content"])
    application.include_router(search.router, prefix="/api/v1/search", tags=["Search"])
    application.include_router(bookmarks.router, prefix="/api/v1/bookmarks", tags=["Bookmarks"])
    application.include_router(notifications.router, prefix="/api/v1/notifications", tags=["Notifications"])
    application.include_router(feed.router, prefix="/api/v1/feed", tags=["Feed"])
    application.include_router(admin.router, prefix="/api/v1/admin", tags=["Admin"])
    
    @application.get("/health")
    async def health_check():
        """Health check endpoint"""
        return {
            "status": "healthy",
            "version": settings.APP_VERSION,
            "environment": settings.ENVIRONMENT,
        }
    
    @application.get("/")
    async def root():
        """Root endpoint"""
        return {
            "name": settings.APP_NAME,
            "version": settings.APP_VERSION,
            "message": "Welcome to LawShots India API",
        }
    
    return application


app = create_application()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        workers=settings.WORKERS if not settings.DEBUG else 1,
    )
