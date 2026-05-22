"""
Crypto Tracker Module
=====================
Real-time cryptocurrency price tracking using CoinGecko API.
"""

import httpx
from typing import Dict, List, Optional
from datetime import datetime, timedelta


class CryptoTracker:
    """Track cryptocurrency prices using CoinGecko (free, no API key)."""
    
    BASE_URL = "https://api.coingecko.com/api/v3"
    
    # Popular coins to track
    COINS = {
        "bitcoin": {"symbol": "BTC", "name": "Bitcoin"},
        "ethereum": {"symbol": "ETH", "name": "Ethereum"},
        "solana": {"symbol": "SOL", "name": "Solana"},
        "binancecoin": {"symbol": "BNB", "name": "BNB"},
        "ripple": {"symbol": "XRP", "name": "XRP"},
        "cardano": {"symbol": "ADA", "name": "Cardano"},
        "dogecoin": {"symbol": "DOGE", "name": "Dogecoin"},
        "polkadot": {"symbol": "DOT", "name": "Polkadot"},
        "avalanche-2": {"symbol": "AVAX", "name": "Avalanche"},
        "chainlink": {"symbol": "LINK", "name": "Chainlink"},
    }
    
    async def get_prices(self) -> Dict:
        """
        Get current prices for all tracked coins.
        
        Returns:
            Dict with coin data including price, change, volume, market cap
        """
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(
                    f"{self.BASE_URL}/coins/markets",
                    params={
                        "vs_currency": "usd",
                        "ids": ",".join(self.COINS.keys()),
                        "order": "market_cap_desc",
                        "per_page": len(self.COINS),
                        "page": 1,
                        "sparkline": False,
                        "price_change_percentage": "1h,24h,7d"
                    }
                )
                
                if response.status_code == 200:
                    data = response.json()
                    return {
                        "coins": [
                            {
                                "id": coin["id"],
                                "symbol": coin["symbol"].upper(),
                                "name": coin["name"],
                                "price": coin["current_price"],
                                "change_1h": coin.get("price_change_percentage_1h_in_currency", 0),
                                "change_24h": coin.get("price_change_percentage_24h", 0),
                                "change_7d": coin.get("price_change_percentage_7d_in_currency", 0),
                                "volume_24h": coin["total_volume"],
                                "market_cap": coin["market_cap"],
                                "image": coin["image"]
                            }
                            for coin in data
                        ],
                        "updated_at": datetime.now().isoformat()
                    }
                else:
                    return {"coins": [], "error": f"API error: {response.status_code}"}
                    
        except Exception as e:
            return {"coins": [], "error": str(e)}
    
    async def get_history(self, coin_id: str, days: int = 7) -> Dict:
        """
        Get price history for a coin.
        
        Args:
            coin_id: CoinGecko coin ID (e.g., 'bitcoin')
            days: Number of days of history
            
        Returns:
            Dict with price history data
        """
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(
                    f"{self.BASE_URL}/coins/{coin_id}/market_chart",
                    params={
                        "vs_currency": "usd",
                        "days": days,
                        "interval": "daily" if days > 1 else "hourly"
                    }
                )
                
                if response.status_code == 200:
                    data = response.json()
                    return {
                        "coin_id": coin_id,
                        "prices": [
                            {"timestamp": p[0], "price": p[1]}
                            for p in data["prices"]
                        ],
                        "volumes": [
                            {"timestamp": v[0], "volume": v[1]}
                            for v in data["total_volumes"]
                        ],
                        "market_caps": [
                            {"timestamp": m[0], "market_cap": m[1]}
                            for m in data["market_caps"]
                        ]
                    }
                else:
                    return {"error": f"API error: {response.status_code}"}
                    
        except Exception as e:
            return {"error": str(e)}
    
    async def get_dominance(self) -> Dict:
        """
        Get market dominance percentages.
        
        Returns:
            Dict with dominance data
        """
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(f"{self.BASE_URL}/global")
                
                if response.status_code == 200:
                    data = response.json()["data"]
                    return {
                        "total_market_cap": data["total_market_cap"]["usd"],
                        "total_volume": data["total_volume"]["usd"],
                        "btc_dominance": data["market_cap_percentage"]["btc"],
                        "eth_dominance": data["market_cap_percentage"]["eth"],
                        "active_cryptos": data["active_cryptocurrencies"]
                    }
                else:
                    return {"error": f"API error: {response.status_code}"}
                    
        except Exception as e:
            return {"error": str(e)}
    
    async def search_coin(self, query: str) -> List[Dict]:
        """
        Search for a coin by name or symbol.
        
        Args:
            query: Search query
            
        Returns:
            List of matching coins
        """
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(
                    f"{self.BASE_URL}/search",
                    params={"query": query}
                )
                
                if response.status_code == 200:
                    coins = response.json()["coins"]
                    return [
                        {
                            "id": coin["id"],
                            "symbol": coin["symbol"].upper(),
                            "name": coin["name"],
                            "market_cap_rank": coin.get("market_cap_rank")
                        }
                        for coin in coins[:10]
                    ]
                else:
                    return []
                    
        except Exception as e:
            return []
