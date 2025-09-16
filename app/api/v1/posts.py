from fastapi import APIRouter, Query
from typing import Optional
from app.services.cache import cache_set, cache_get
import httpx

router = APIRouter()

POSTS_API_URL = "https://jsonplaceholder.typicode.com/posts"  # Example external API

@router.get("/")
def get_posts(q: Optional[str] = Query(None), page: int = 1, limit: int = 10):
    cache_key = f"posts:{q}:{page}:{limit}"
    cached = cache_get(cache_key)
    if cached:
        return {"source": "cache", "data": cached}

    resp = httpx.get(POSTS_API_URL)
    posts = resp.json()
    
    # Filter
    if q:
        posts = [p for p in posts if q.lower() in p["title"].lower()]

    # Pagination
    start = (page - 1) * limit
    end = start + limit
    paginated = posts[start:end]

    cache_set(cache_key, paginated)
    return {"source": "api", "data": paginated}

@router.get("/{post_id}")
def get_post(post_id: int):
    resp = httpx.get(f"{POSTS_API_URL}/{post_id}")
    return resp.json()
