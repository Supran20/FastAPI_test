from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from typing import Optional
from pydantic import BaseModel
import jwt  

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


SECRET_KEY = "your-secret-key"
ALGORITHM = "HS256"


class User(BaseModel):
    id: int
    username: str
    is_admin: bool = False

fake_users_db = {
    "user1": {"id": 1, "username": "user1", "is_admin": False},
    "admin": {"id": 2, "username": "admin", "is_admin": True},
}

def get_user_from_db(username: str) -> Optional[User]:
    user = fake_users_db.get(username)
    if user:
        return User(**user)
    return None

def get_current_user(token: str = Depends(oauth2_scheme)) -> User:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication credentials",
            )
        user = get_user_from_db(username)
        if user is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found",
            )
        return user
    except jwt.PyJWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
        )

def get_current_admin_user(current_user: User = Depends(get_current_user)) -> User:
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User does not have enough privileges",
        )
    return current_user
