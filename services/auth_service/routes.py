from fastapi import APIRouter, Depends,HTTPException, status
from sqlalchemy.orm import Session
from . import schemas, service
from db.database import get_db
from services.auth_service.schemas import UserLogin, TokenResponse
from services.auth_service.models import User
from core.security import pwd_context, create_access_token

from .schemas import ForgotPasswordRequest, ResetPasswordRequest

router = APIRouter(tags=["Authentication"])

@router.post("/signup", response_model=schemas.UserOut)
def signup(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return service.register(user, db)

@router.post("/login", response_model=TokenResponse)
def login(user_cred: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == user_cred.email).first()
    if not user or not pwd_context.verify(user_cred.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    access_token = create_access_token(data={"sub": user.email})
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user_name": user.full_name or "",
        "role": user.role
    }

################################ password reset ###############################

@router.post("/forgot-password")
def forgot_password(req: ForgotPasswordRequest, db: Session = Depends(get_db)):
    return service.forgot_password(req.email, db)

@router.post("/reset-password")
def reset_password(req: ResetPasswordRequest, db: Session = Depends(get_db)):
    return service.reset_password(req.token, req.new_password, db)
