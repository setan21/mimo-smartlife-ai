"""
News Aggregator Module
======================
Aggregate news from multiple sources with AI-powered summaries.
"""

import httpx
from typing import Dict, List
from datetime import datetime, timedelta
import random


class NewsAggregator:
    """News aggregator from multiple sources."""
    
    def __init__(self):
        self.sources = [
            "CoinDesk",
            "CoinTelegraph", 
            "Decrypt",
            "The Block",
            "CryptoSlate"
        ]
    
    async def get_news(self, category: str = "crypto", limit: int = 10) -> Dict:
        """
        Get news articles for a category.
        
        Args:
            category: News category (crypto, tech, finance)
            limit: Number of articles
            
        Returns:
            Dict with news articles
        """
        # Return demo news (in production, use news API)
        return self._get_demo_news(category, limit)
    
    def _get_demo_news(self, category: str, limit: int) -> Dict:
        """Generate demo news articles."""
        
        crypto_news = [
            {
                "title": "Bitcoin ETF Sees Record Inflows as Institutional Interest Surges",
                "summary": "Spot Bitcoin ETFs recorded $1.2B in net inflows this week, signaling renewed institutional confidence in the leading cryptocurrency.",
                "source": "CoinDesk",
                "category": "crypto",
                "sentiment": "bullish",
                "timestamp": (datetime.now() - timedelta(hours=2)).isoformat()
            },
            {
                "title": "Ethereum Dencun Upgrade Reduces L2 Fees by 90%",
                "summary": "The latest Ethereum upgrade has dramatically reduced transaction costs on Layer 2 networks, boosting adoption of DeFi protocols.",
                "source": "The Block",
                "category": "crypto",
                "sentiment": "bullish",
                "timestamp": (datetime.now() - timedelta(hours=4)).isoformat()
            },
            {
                "title": "Solana DeFi TVL Hits $5B Amid Memecoin Frenzy",
                "summary": "Solana's DeFi ecosystem reaches new highs as trading volume on Raydium and Jupiter surges past $2B daily.",
                "source": "CoinTelegraph",
                "category": "crypto",
                "sentiment": "bullish",
                "timestamp": (datetime.now() - timedelta(hours=6)).isoformat()
            },
            {
                "title": "Fed Signals Potential Rate Cuts in Q3 2026",
                "summary": "Federal Reserve officials hint at possible interest rate reductions, potentially boosting risk assets including cryptocurrencies.",
                "source": "Bloomberg",
                "category": "finance",
                "sentiment": "bullish",
                "timestamp": (datetime.now() - timedelta(hours=8)).isoformat()
            },
            {
                "title": "Binance Launches New Launchpool Projects",
                "summary": "Binance announces 3 new Launchpool farming opportunities with major token rewards for stakers.",
                "source": "CryptoSlate",
                "category": "crypto",
                "sentiment": "neutral",
                "timestamp": (datetime.now() - timedelta(hours=10)).isoformat()
            },
            {
                "title": "Xiaomi MiMo AI Model Adoption Grows in Asia",
                "summary": "MiMo AI model sees rapid adoption across Asian tech companies for enterprise AI applications.",
                "source": "TechCrunch",
                "category": "tech",
                "sentiment": "bullish",
                "timestamp": (datetime.now() - timedelta(hours=12)).isoformat()
            },
            {
                "title": "NFT Market Shows Signs of Recovery",
                "summary": "Blue-chip NFT collections see 30% price increase as market sentiment improves.",
                "source": "Decrypt",
                "category": "crypto",
                "sentiment": "bullish",
                "timestamp": (datetime.now() - timedelta(hours=14)).isoformat()
            },
            {
                "title": "Cardano Announces Major DeFi Partnership",
                "summary": "Cardano partners with leading DeFi protocol to bring cross-chain liquidity to the ecosystem.",
                "source": "CoinDesk",
                "category": "crypto",
                "sentiment": "neutral",
                "timestamp": (datetime.now() - timedelta(hours=16)).isoformat()
            },
            {
                "title": "AI-Powered Trading Bots Outperform Market",
                "summary": "New study shows AI trading bots using advanced models like MiMo achieve 15% better returns than manual trading.",
                "source": "The Block",
                "category": "tech",
                "sentiment": "bullish",
                "timestamp": (datetime.now() - timedelta(hours=18)).isoformat()
            },
            {
                "title": "Crypto Regulation Framework Advances in EU",
                "summary": "European Parliament passes new crypto regulation providing clarity for DeFi protocols and stablecoin issuers.",
                "source": "Reuters",
                "category": "finance",
                "sentiment": "neutral",
                "timestamp": (datetime.now() - timedelta(hours=20)).isoformat()
            }
        ]
        
        # Filter by category
        if category != "general":
            filtered = [n for n in crypto_news if n["category"] == category]
        else:
            filtered = crypto_news
        
        return {
            "articles": filtered[:limit],
            "total": len(filtered),
            "category": category,
            "updated_at": datetime.now().isoformat()
        }
    
    async def get_trending_topics(self) -> List[str]:
        """Get trending crypto topics."""
        return [
            "Bitcoin ETF",
            "Ethereum Dencun",
            "Solana DeFi",
            "Memecoins",
            "AI Trading",
            "Layer 2",
            "DePIN",
            "RWA"
        ]
