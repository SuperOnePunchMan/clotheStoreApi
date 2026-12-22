from fastapi import HTTPException, status
import os
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from app.schemas.user import UserCreate
from app.core.security import hash_password, verify_password, create_access_token
from app.models.user import User

def register_user(payload: UserCreate, db: Session):
    """TODO: Register a customer and return its public profile."""
    try:
        existing_email= db.query(User).filter_by(email=payload.email).first()
        if existing_email:
            raise HTTPException(status_code=400, detail="Email already exists")
        hashpass_word=  hash_password(payload.password)
        if payload.role:
            new_user= User(
                        email= payload.email,
                        hashed_password= hashpass_word,
                        full_name= payload.full_name,
                        role=payload.role
                    )
            db.add(new_user)
            db.commit()
            db.refresh(new_user)
        # TODO 1: Reject an email already in use with 400.
        # TODO 2: Hash the password; never persist the submitted password.
        new_user= User(
            email= payload.email,
            hashed_password= hashpass_word,
            full_name= payload.full_name
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    except Exception as e:
        raise HTTPException (status_code=400, detail=str(e))
    # TODO 3: Create a customer User, commit, refresh, and return it (201).
    #raise HTTPException(status_code=501, detail="Not implemented")

def login_user(email: str, password: str, db: Session):
    """TODO: Verify credentials and return a signed bearer token."""
    try:
        email= email
        password= password
        user_info= db.query(User).filter_by(email=email).first()
        if not user_info:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="email or password incorrect")
        if not verify_password(password=password,hashed_password=user_info.hashed_password):
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="email or password incorrect")
        access_token= create_access_token(subject= user_info.email, role=user_info.role)

        res =JSONResponse(
            status_code=200,
            content={
                "message":"Login successfull",
                "data":{
                    "access_token":access_token
                }
            }
        )
        print(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))
        res.set_cookie(
            key="access_token",
            value=access_token,
            httponly=True,
            max_age= (int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))*3600),
            #expires=(int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))*3600),
            secure=False,
            samesite="lax",
            path="/",
            domain=None
        )
        print(access_token)
        return res
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
def get_user_profile(current_user, db:Session):
    """TODO: Return the authenticated user's safe profile."""
    try:
        email=current_user.get("email")
        fetch_user= db.query(User).filter_by(email=email).first()
        if not fetch_user:
            raise HTTPException(status_code=404, detail="User info not found")
        return fetch_user
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    
    # TODO 1: Return current_user; response schema excludes password hash.
    raise HTTPException(status_code=501, detail="Not implemented")
