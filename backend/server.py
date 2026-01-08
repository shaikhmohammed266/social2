
from fastapi import FastAPI, APIRouter, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime, timezone, timedelta
import uuid
import random
import os
import logging

app = FastAPI()
api_router = APIRouter()

class AnalyticsOverview(BaseModel):
    avg_engagement: float
    avg_ctr: float
    follower_growth: float
    post_count: int


class AnalyticsOverview(BaseModel):
    total_likes: int
    total_comments: int
    total_shares: int
    avg_engagement_rate: float
    avg_ctr: float
    follower_growth: float
    post_count: int


class AIQueryRequest(BaseModel):
    query: str
    session_id: Optional[str] = None


class AIQueryResponse(BaseModel):
    response: str
    session_id: str



from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient


from pathlib import Path

from pydantic import BaseModel

class AnalyticsOverview(BaseModel):
    avg_engagement: float
    avg_ctr: float
    follower_growth: float
    post_count: int

from pydantic import BaseModel

class ContentComparison(BaseModel):
    content_type: str
    avg_engagement: float
    avg_likes: int
    avg_comments: int
    avg_shares: int
    avg_reach: int
    post_count: int



from typing import List, Optional
import uuid
from datetime import datetime, timezone, timedelta
import random
ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
from motor.motor_asyncio import AsyncIOMotorClient
import os

@api_router.get("/analytics/overview", response_model=AnalyticsOverview)
async def get_analytics_overview(
    platform: Optional[str] = None,
    date_range: Optional[str] = "monthly"
):
    filtered_posts = mock_posts

    if not filtered_posts:
        return AnalyticsOverview(
    total_likes=sum(p["likes"] for p in filtered_posts),
    total_comments=sum(p["comments"] for p in filtered_posts),
    total_shares=sum(p["shares"] for p in filtered_posts),
    avg_engagement_rate=round(
        sum(p["engagement_rate"] for p in filtered_posts) / len(filtered_posts), 4
    ),
    avg_ctr=round(
        sum(p["click_through_rate"] for p in filtered_posts) / len(filtered_posts), 4
    ),
    follower_growth=round(random.uniform(2.5, 8.5), 2),
    post_count=len(filtered_posts)
)

        

    return AnalyticsOverview(
    total_likes=sum(p["likes"] for p in filtered_posts),
    total_comments=sum(p["comments"] for p in filtered_posts),
    total_shares=sum(p["shares"] for p in filtered_posts),
    avg_engagement_rate=round(
        sum(p["engagement_rate"] for p in filtered_posts) / len(filtered_posts),
        4
    ),
    avg_ctr=round(
        sum(p["click_through_rate"] for p in filtered_posts) / len(filtered_posts),
        4
    ),
    follower_growth=round(random.uniform(2.5, 8.5), 2),
    post_count=len(filtered_posts)
)

@api_router.get("/analytics/posts")
async def get_posts(
    platform: Optional[str] = None,
    content_type: Optional[str] = None,
    date_range: Optional[str] = "monthly",
    limit: int = 50
):
    filtered_posts = mock_posts
    
    if platform and platform != "all":
        filtered_posts = [p for p in filtered_posts if p["platform"] == platform]
    
    if content_type and content_type != "all":
        filtered_posts = [p for p in filtered_posts if p["content_type"] == content_type]
    
    now = datetime.now(timezone.utc)
    if date_range == "daily":
        cutoff = now - timedelta(days=1)
    elif date_range == "weekly":
        cutoff = now - timedelta(days=7)
    else:
        cutoff = now - timedelta(days=30)
    
    filtered_posts = [p for p in filtered_posts if datetime.fromisoformat(p["posted_at"]) > cutoff]
    
    return {"posts": filtered_posts[:limit], "total": len(filtered_posts)}

@api_router.get("/analytics/comparison", response_model=List[ContentComparison])
async def get_content_comparison(
    platform: Optional[str] = None,
    date_range: Optional[str] = "monthly"
):
    filtered_posts = mock_posts
    
    if platform and platform != "all":
        filtered_posts = [p for p in filtered_posts if p["platform"] == platform]
    
    now = datetime.now(timezone.utc)
    if date_range == "daily":
        cutoff = now - timedelta(days=1)
    elif date_range == "weekly":
        cutoff = now - timedelta(days=7)
    else:
        cutoff = now - timedelta(days=30)
    
    filtered_posts = [p for p in filtered_posts if datetime.fromisoformat(p["posted_at"]) > cutoff]
    
    comparisons = []
    for content_type in CONTENT_TYPES:
        type_posts = [p for p in filtered_posts if p["content_type"] == content_type]
        if type_posts:
            comparisons.append(ContentComparison(
                content_type=content_type,
                avg_engagement=round(sum(p["engagement_rate"] for p in type_posts) / len(type_posts) * 100, 2),
                avg_likes=int(sum(p["likes"] for p in type_posts) / len(type_posts)),
                avg_comments=int(sum(p["comments"] for p in type_posts) / len(type_posts)),
                avg_shares=int(sum(p["shares"] for p in type_posts) / len(type_posts)),
                avg_reach=int(sum(p["reach"] for p in type_posts) / len(type_posts)),
                post_count=len(type_posts)
            ))
    
    return sorted(comparisons, key=lambda x: x.avg_engagement, reverse=True)

from pydantic import BaseModel
from typing import Optional

class AIQueryRequest(BaseModel):
    query: str
    session_id: Optional[str] = None

class AIQueryResponse(BaseModel):
    response: str
    session_id: str


@api_router.post("/ai/query", response_model=AIQueryResponse)
async def ai_query(request: AIQueryRequest):
    """
    Local rule-based AI (no Emergent, no external API).
    """

    query = request.query.lower()
    session_id = request.session_id or str(uuid.uuid4())

    if "engagement" in query:
        response = (
            "Reels and short videos have the highest engagement. "
            "They perform significantly better than static posts."
        )

    elif "best time" in query or "when" in query:
        response = (
            "Best posting times are weekdays between 10 AM–12 PM "
            "and evenings from 7 PM–9 PM."
        )

    elif "platform" in query:
        response = (
            "Instagram and YouTube are the top-performing platforms "
            "for reach and engagement."
        )

    elif "content" in query or "format" in query:
        response = (
            "Video-based content such as reels performs better. "
            "Including questions increases comments."
        )

    else:
        response = (
            "You can ask about engagement, best posting time, "
            "platform performance, or content strategy."
        )

    return AIQueryResponse(
        response=response,
        session_id=session_id
    )


@app.get("/")
def root():
    return {"status": "API is running"}
