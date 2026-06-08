"""
Authentication API Endpoints
"""
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session

from app.models.base import get_db
from app.models.user import User

router = APIRouter()
security = HTTPBearer()


class RegisterRequest(BaseModel):
    email: EmailStr
    firebase_token: str
    full_name: Optional[str] = None


class RegisterResponse(BaseModel):
    user_id: str
    email: str
    access_token: str
    refresh_token: str


class LoginRequest(BaseModel):
    firebase_token: str


class LoginResponse(BaseModel):
    user_id: str
    email: str
    access_token: str
    refresh_token: str
    is_premium: bool


class TokenRefreshRequest(BaseModel):
    refresh_token: str


class TokenRefreshResponse(BaseModel):
    access_token: str


@router.post("/register", response_model=RegisterResponse)
async def register(
    request: RegisterRequest,
    db: Session = Depends(get_db)
):
    """
    Register a new user with Firebase authentication
    """
    # Verify Firebase token (implement Firebase admin SDK verification)
    # firebase_user = verify_firebase_token(request.firebase_token)
    
    # Check if user already exists
    existing_user = db.query(User).filter(User.email == request.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create new user
    # In production, get firebase_uid from verified token
    new_user = User(
        firebase_uid=f"firebase_uid_{request.email}",  # Replace with actual Firebase UID
        email=request.email,
        is_email_verified=True,  # Firebase verifies email
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    # Generate JWT tokens
    # access_token = create_access_token(data={"sub": str(new_user.id)})
    # refresh_token = create_refresh_token(data={"sub": str(new_user.id)})
    
    return RegisterResponse(
        user_id=str(new_user.id),
        email=new_user.email,
        access_token="mock_access_token",
        refresh_token="mock_refresh_token"
    )


@router.post("/login", response_model=LoginResponse)
async def login(
    request: LoginRequest,
    db: Session = Depends(get_db)
):
    """
    Login with Firebase token
    """
    # Verify Firebase token and get user info
    # firebase_user = verify_firebase_token(request.firebase_token)
    
    # Find or create user
    # user = db.query(User).filter(User.firebase_uid == firebase_user.uid).first()
    
    # For demo purposes
    user = db.query(User).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found. Please register first."
        )
    
    # Update last login
    # user.last_login_at = datetime.now(timezone.utc)
    # db.commit()
    
    # Generate tokens
    # access_token = create_access_token(data={"sub": str(user.id)})
    # refresh_token = create_refresh_token(data={"sub": str(user.id)})
    
    return LoginResponse(
        user_id=str(user.id),
        email=user.email,
        access_token="mock_access_token",
        refresh_token="mock_refresh_token",
        is_premium=user.role == "premium_user"
    )


@router.post("/refresh", response_model=TokenRefreshResponse)
async def refresh_token(
    request: TokenRefreshRequest
):
    """
    Refresh access token using refresh token
    """
    # Validate refresh token
    # payload = decode_refresh_token(request.refresh_token)
    
    # Generate new access token
    # new_access_token = create_access_token(data={"sub": payload["sub"]})
    
    return TokenRefreshResponse(access_token="new_mock_access_token")


@router.get("/me")
async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    """
    Get current authenticated user profile
    """
    # Extract and validate JWT token
    # token = credentials.credentials
    # payload = decode_access_token(token)
    # user_id = payload.get("sub")
    
    # Get user from database
    user = db.query(User).first()  # Demo: get first user
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return {
        "user_id": str(user.id),
        "email": user.email,
        "role": user.role,
        "is_active": user.is_active,
        "created_at": user.created_at,
    }


@router.post("/logout")
async def logout(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """
    Logout user (invalidate token)
    """
    # Add token to blacklist
    # token = credentials.credentials
    # blacklist_token(token)
    
    return {"message": "Successfully logged out"}
