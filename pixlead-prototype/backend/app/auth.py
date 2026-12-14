# Simple Authentication (JWT style skeleton)

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from typing import Optional
import jwt
from datetime import datetime, timedelta

security = HTTPBearer()

SECRET_KEY = "pixlead-ai-secret-key-change-in-production"
ALGORITHM = "HS256"

class User(BaseModel):
    username: str
    role: str  # IT_Admin, Marketing_Head, Marketing_User

# Demo users (replace with database later)
USERS = {
    "admin": {"password": "admin123", "role": "IT_Admin"},
    "marketing": {"password": "marketing123", "role": "Marketing_Head"},
    "user": {"password": "user123", "role": "Marketing_User"},
}

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(hours=24)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        return {"username": username, "role": payload.get("role")}
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

# Login endpoint example
class LoginRequest(BaseModel):
    username: str
    password: str

def login(request: LoginRequest):
    user = USERS.get(request.username)
    if not user or user["password"] != request.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    token = create_access_token({"sub": request.username, "role": user["role"]})
    return {"access_token": token, "token_type": "bearer", "role": user["role"]}
