from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()


import json,os

import redis

redis_client = redis.Redis(

    host=os.getenv("REDIS_HOST", "localhost"),

    port=int(os.getenv("REDIS_PORT", 6379)),

    decode_responses=True

)


app = FastAPI()

class UserCreate(BaseModel):
    name: str

class IgPostCreate(BaseModel):
    user_id: int
    image_url: str
    caption:str



@app.post("/users")
def create_user(user: UserCreate):
    user_id = 99
    return {"user_id": user_id}

@app.post("/posts")
def create_post(ig_post: IgPostCreate):
    post_id = 102
    return {"post_id": post_id}

@app.get("/feed/{user_id}")
@app.get("/feed/{user_id}")
def get_feed(user_id: int):
    cache_key = f"feed:{user_id}"

    # 1. Check cache
    cached = redis_client.get(cache_key)
    if cached:
        print("Cache HIT")
        return json.loads(cached)

    print("Cache MISS")

    # 2. Simulate DB fetch
    posts = [
        {
            "post_id": 102,
            "image_url": "https://example.com/image.jpg",
            "caption": "My post"
        }
    ]

    # 3. Store in cache (TTL 60 sec)
    redis_client.setex(cache_key, 60, json.dumps({"posts": posts}))

    return {"posts": posts}