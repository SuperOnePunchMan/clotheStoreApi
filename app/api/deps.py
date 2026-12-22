from fastapi import Depends, HTTPException, status,Request
from fastapi.security import OAuth2PasswordBearer
from dotenv import load_dotenv
import jwt, os
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.user import User
from app.core.config import settings


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

load_dotenv()

def get_current_user(request:Request,db: Session = Depends(get_db)) -> User:
    """TODO: Decode bearer JWT, validate subject, and fetch the active user."""
    try:
        tokens= request.cookies.get("access_token")
        if tokens is None:
            raise HTTPException(
                status_code= status.HTTP_401_UNAUTHORIZED,
                detail=" Invalid token")
        
        payload= jwt.decode(tokens, key=settings.secret_key,
                            algorithms=settings.algorithm)
        role= payload.get("role")
        email=payload.get("sub")

        return{"email":email,"role": role}

    except Exception as e:
        raise HTTPException(status_code=401,
                            detail=str(e))


    # TODO 1: Decode token and require a valid subject claim.x  x   
    # TODO 2: Fetch the user; return 401 for invalid, missing, or inactive accounts.


def get_current_admin(allowed_roles:str="admin",current_user: User = Depends(get_current_user)) -> User:
    if current_user.get("role") != allowed_roles:
        raise HTTPException (status_code=status.HTTP_403_FORBIDDEN,
                            detail="You Do Not Have ACCESS To Open This RESOURCE")
    return current_user
        #"""TODO: Permit administrators only; return 403 for customers."""
        # TODO 1: Compare current_user.role to the admin role.
        #raise HTTPException(status_code=501, detail="Not implemented")
