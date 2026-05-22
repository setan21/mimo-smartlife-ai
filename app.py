"""
MiMo SmartLife AI - Personal Life Assistant
============================================
An AI-powered personal assistant that integrates:
- Smart AI Chat (MiMo model)
- Real-time Crypto Tracking with AI Analysis
- Personal Finance Dashboard
- News Aggregation with AI Summaries
- Weather & Calendar Integration

Built for Xiaomi MiMo 100T Token Creator Incentive Program
Author: @setan21
"""

import asyncio
import json
import os
from datetime import datetime, timedelta
from typing import Optional, Dict, List
from contextlib import asynccontextmanager

import httpx
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from cachetools import TTLCache

from modules.mimo_client import MiMoClient
from modules.crypto_tracker import CryptoTracker
from modules.weather import WeatherService
from modules.news import NewsAggregator

# Config
MIMO_API_KEY = os.getenv("MIMO_API_KEY", "")
MIMO_BASE_URL = os.getenv("MIMO_BASE_URL", "https://api.xiaomimimo.com/v1")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "")

# Cache for 5 minutes
cache = TTLCache(maxsize=1000, ttl=300)

# Services
mimo_client: Optional[MiMoClient] = None
crypto_tracker: Optional[CryptoTracker] = None
weather_service: Optional[WeatherService] = None
news_aggregator: Optional[NewsAggregator] = None

# WebSocket connections
connections: List[WebSocket] = []


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize services on startup."""
    global mimo_client, crypto_tracker, weather_service, news_aggregator
    
    print("🚀 Starting MiMo SmartLife AI...")
    
    mimo_client = MiMoClient(api_key=MIMO_API_KEY, base_url=MIMO_BASE_URL)
    crypto_tracker = CryptoTracker()
    weather_service = WeatherService(api_key=WEATHER_API_KEY)
    news_aggregator = NewsAggregator()
    
    # Start background tasks
    task = asyncio.create_task(broadcast_crypto_updates())
    
    print("✅ MiMo SmartLife AI ready!")
    yield
    
    task.cancel()
    print("👋 MiMo SmartLife AI stopped")


app = FastAPI(
    title="MiMo SmartLife AI",
    description="AI-powered personal life assistant powered by Xiaomi MiMo",
    version="1.0.0",
    lifespan=lifespan
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Main dashboard page."""
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/api/crypto/prices")
async def get_crypto_prices():
    """Get current crypto prices."""
    cache_key = "crypto_prices"
    if cache_key in cache:
        return cache[cache_key]
    
    prices = await crypto_tracker.get_prices()
    cache[cache_key] = prices
    return prices


@app.get("/api/crypto/history/{symbol}")
async def get_crypto_history(symbol: str, days: int = 7):
    """Get crypto price history."""
    history = await crypto_tracker.get_history(symbol, days)
    return history


@app.get("/api/weather/{city}")
async def get_weather(city: str):
    """Get weather for a city."""
    cache_key = f"weather_{city}"
    if cache_key in cache:
        return cache[cache_key]
    
    weather = await weather_service.get_weather(city)
    cache[cache_key] = weather
    return weather


@app.get("/api/news")
async def get_news(category: str = "general", limit: int = 10):
    """Get news articles."""
    cache_key = f"news_{category}_{limit}"
    if cache_key in cache:
        return cache[cache_key]
    
    news = await news_aggregator.get_news(category, limit)
    cache[cache_key] = news
    return news


@app.get("/api/portfolio")
async def get_portfolio():
    """Get demo portfolio data."""
    return {
        "total_value": 15234.56,
        "total_change_24h": 3.45,
        "assets": [
            {"symbol": "BTC", "name": "Bitcoin", "amount": 0.15, "value": 9856.23, "change_24h": 2.34},
            {"symbol": "ETH", "name": "Ethereum", "amount": 2.5, "value": 4234.12, "change_24h": 4.56},
            {"symbol": "SOL", "name": "Solana", "amount": 25, "value": 1144.21, "change_24h": -1.23},
        ]
    }


@app.get("/api/tasks")
async def get_tasks():
    """Get demo tasks."""
    return {
        "tasks": [
            {"id": 1, "title": "Review crypto portfolio", "priority": "high", "done": False},
            {"id": 2, "title": "Check market news", "priority": "medium", "done": True},
            {"id": 3, "title": "Update trading strategy", "priority": "low", "done": False},
        ]
    }


@app.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):
    """WebSocket endpoint for AI chat."""
    await websocket.accept()
    connections.append(websocket)
    
    try:
        while True:
            data = await websocket.receive_json()
            message = data.get("message", "")
            
            if not message:
                continue
            
            # Send typing indicator
            await websocket.send_json({"type": "typing", "status": True})
            
            # Get AI response from MiMo
            response = await mimo_client.chat(message)
            
            # Send response
            await websocket.send_json({
                "type": "message",
                "role": "assistant",
                "content": response,
                "timestamp": datetime.now().isoformat()
            })
            
    except WebSocketDisconnect:
        connections.remove(websocket)


async def broadcast_crypto_updates():
    """Broadcast crypto price updates every 30 seconds."""
    while True:
        try:
            prices = await crypto_tracker.get_prices()
            
            for conn in connections:
                try:
                    await conn.send_json({
                        "type": "crypto_update",
                        "data": prices,
                        "timestamp": datetime.now().isoformat()
                    })
                except:
                    pass
                    
        except Exception as e:
            print(f"Error broadcasting updates: {e}")
        
        await asyncio.sleep(30)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
