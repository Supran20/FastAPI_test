# app/main.py
from fastapi import FastAPI
from app.api.v1 import auth, profile, posts, admin

app = FastAPI()

app.include_router(auth.router)
app.include_router(profile.router)
app.include_router(posts.router)
app.include_router(admin.router)  
