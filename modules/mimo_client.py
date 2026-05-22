"""
MiMo API Client
================
Integration with Xiaomi MiMo model for AI chat and analysis.

API Documentation: https://platform.xiaomimimo.com/docs
"""

import httpx
from typing import List, Dict, Optional
from datetime import datetime


class MiMoClient:
    """Client for Xiaomi MiMo AI model API."""
    
    def __init__(self, api_key: str, base_url: str = "https://api.xiaomimimo.com/v1"):
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.model = "mimo-v2-omni"
        self.conversation_history: List[Dict] = []
        
        # System prompt for SmartLife assistant
        self.system_prompt = """You are MiMo SmartLife AI, a helpful personal assistant powered by Xiaomi MiMo model.

You help users with:
1. Crypto market analysis and trading insights
2. Personal finance management
3. Daily task organization
4. Weather and news information
5. General questions and conversations

You respond in a friendly, concise manner. You can analyze market trends, provide investment insights, and help users make informed decisions.

When analyzing crypto, consider:
- Price trends and momentum
- Market sentiment
- Risk factors
- Diversification strategies

Keep responses focused and actionable."""
    
    async def chat(self, message: str, system_prompt: Optional[str] = None) -> str:
        """
        Send a message to MiMo model and get response.
        
        Args:
            message: User message
            system_prompt: Optional custom system prompt
            
        Returns:
            AI response text
        """
        # Add to conversation history
        self.conversation_history.append({
            "role": "user",
            "content": message,
            "timestamp": datetime.now().isoformat()
        })
        
        # Keep history manageable (last 10 messages)
        if len(self.conversation_history) > 10:
            self.conversation_history = self.conversation_history[-10:]
        
        # Build messages array
        messages = []
        
        # Add system prompt
        messages.append({
            "role": "system",
            "content": system_prompt or self.system_prompt
        })
        
        # Add conversation history
        for msg in self.conversation_history:
            messages.append({
                "role": msg["role"],
                "content": msg["content"]
            })
        
        try:
            async with httpx.AsyncClient(timeout=60.0) as client:
                response = await client.post(
                    f"{self.base_url}/chat/completions",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": self.model,
                        "messages": messages,
                        "max_tokens": 1000,
                        "temperature": 0.7,
                        "stream": False
                    }
                )
                
                if response.status_code == 200:
                    data = response.json()
                    assistant_message = data["choices"][0]["message"]["content"]
                    
                    # Add to history
                    self.conversation_history.append({
                        "role": "assistant",
                        "content": assistant_message,
                        "timestamp": datetime.now().isoformat()
                    })
                    
                    return assistant_message
                else:
                    return f"Error: API returned status {response.status_code}"
                    
        except Exception as e:
            return f"Error: {str(e)}"
    
    async def analyze_crypto(self, symbol: str, price_data: Dict) -> str:
        """
        Analyze crypto price data using MiMo model.
        
        Args:
            symbol: Crypto symbol (e.g., BTC, ETH)
            price_data: Price history data
            
        Returns:
            Analysis text
        """
        prompt = f"""Analyze the following {symbol} price data and provide trading insights:

Current Price: ${price_data.get('current_price', 'N/A')}
24h Change: {price_data.get('price_change_percentage_24h', 'N/A')}%
7d Change: {price_data.get('price_change_percentage_7d', 'N/A')}%
24h Volume: ${price_data.get('total_volume', {}).get('usd', 'N/A')}
Market Cap: ${price_data.get('market_cap', {}).get('usd', 'N/A')}

Provide:
1. Short-term trend analysis (next 24-48 hours)
2. Key support/resistance levels
3. Risk assessment
4. Trading recommendation (buy/hold/sell)

Keep it concise and actionable."""

        return await self.chat(prompt, system_prompt="You are a professional crypto analyst. Provide data-driven analysis in a clear, concise format.")
    
    async def summarize_news(self, headlines: List[str]) -> str:
        """
        Summarize news headlines using MiMo model.
        
        Args:
            headlines: List of news headlines
            
        Returns:
            Summary text
        """
        prompt = f"""Summarize these news headlines into key insights:

{chr(10).join(f'- {h}' for h in headlines[:10])}

Provide:
1. Main themes/trends
2. Impact on crypto/markets
3. Key takeaways

Keep it brief."""

        return await self.chat(prompt, system_prompt="You are a news analyst. Summarize information concisely.")
    
    def clear_history(self):
        """Clear conversation history."""
        self.conversation_history = []
