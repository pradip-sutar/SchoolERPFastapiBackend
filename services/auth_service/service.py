from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from . import repository, schemas
from core.security import create_access_token
from db.database import get_db
from utils.email_utils import send_email

from core.security import create_password_reset_token, verify_password_reset_token, get_password_hash


def register(user: schemas.UserCreate, db: Session):
    existing_user = repository.get_user_by_email(db, user.email)
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    user_obj = repository.create_user(db, user)
    print(f"Sending email to {user.email}")

    send_email(
        recipient=user.email,
        subject="Your Login Credentials",
        body=f"Hello {user.full_name or ''},\nYour login ID: {user.email}\nPassword: {user.password}"
    )
    print(f"Email sent to {user.email}")
    return user_obj

def login(user: schemas.UserLogin, db: Session):
    db_user = repository.authenticate_user(db, user.email, user.password)
    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token(data={"sub": db_user.email})
    return {"access_token": token, "token_type": "bearer"}

############################### password reset ###############################

def forgot_password(email: str, db: Session):
    user = repository.get_user_by_email(db, email)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    token = create_password_reset_token(user.email)
    reset_link = f"http://your-frontend-domain.com/reset-password?token={token}"

    send_email(
        recipient=email,
        subject="Password Reset Request",
        body=f"Click the link below to reset your password:\n{reset_link}"
    )
    return {"msg": "Password reset email sent"}

def reset_password(token: str, new_password: str, db: Session):
    email = verify_password_reset_token(token)
    if not email:
        raise HTTPException(status_code=400, detail="Invalid or expired token")
    
    user = repository.get_user_by_email(db, email)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.hashed_password = get_password_hash(new_password)
    db.commit()
    return {"msg": "Password updated successfully"}
