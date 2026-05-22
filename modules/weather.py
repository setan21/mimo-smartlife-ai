"""
Weather Service Module
======================
Weather data using OpenWeatherMap API (free tier).
"""

import httpx
from typing import Dict, Optional
from datetime import datetime


class WeatherService:
    """Weather data service using OpenWeatherMap."""
    
    BASE_URL = "https://api.openweathermap.org/data/2.5"
    
    def __init__(self, api_key: str = ""):
        self.api_key = api_key
    
    async def get_weather(self, city: str = "Jakarta") -> Dict:
        """
        Get current weather for a city.
        
        Args:
            city: City name
            
        Returns:
            Dict with weather data
        """
        # Demo data if no API key
        if not self.api_key:
            return self._get_demo_weather(city)
        
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(
                    f"{self.BASE_URL}/weather",
                    params={
                        "q": city,
                        "appid": self.api_key,
                        "units": "metric"
                    }
                )
                
                if response.status_code == 200:
                    data = response.json()
                    return {
                        "city": data["name"],
                        "country": data["sys"]["country"],
                        "temp": data["main"]["temp"],
                        "feels_like": data["main"]["feels_like"],
                        "humidity": data["main"]["humidity"],
                        "description": data["weather"][0]["description"],
                        "icon": data["weather"][0]["icon"],
                        "wind_speed": data["wind"]["speed"],
                        "timestamp": datetime.now().isoformat()
                    }
                else:
                    return {"error": f"API error: {response.status_code}"}
                    
        except Exception as e:
            return {"error": str(e)}
    
    def _get_demo_weather(self, city: str) -> Dict:
        """Get demo weather data."""
        return {
            "city": city,
            "country": "ID",
            "temp": 28,
            "feels_like": 32,
            "humidity": 75,
            "description": "partly cloudy",
            "icon": "02d",
            "wind_speed": 5.2,
            "timestamp": datetime.now().isoformat(),
            "demo": True
        }
    
    async def get_forecast(self, city: str = "Jakarta", days: int = 5) -> Dict:
        """
        Get weather forecast.
        
        Args:
            city: City name
            days: Number of days
            
        Returns:
            Dict with forecast data
        """
        if not self.api_key:
            return self._get_demo_forecast(city, days)
        
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(
                    f"{self.BASE_URL}/forecast",
                    params={
                        "q": city,
                        "appid": self.api_key,
                        "units": "metric",
                        "cnt": days * 8  # 3-hour intervals
                    }
                )
                
                if response.status_code == 200:
                    data = response.json()
                    return {
                        "city": data["city"]["name"],
                        "forecast": [
                            {
                                "datetime": item["dt_txt"],
                                "temp": item["main"]["temp"],
                                "description": item["weather"][0]["description"],
                                "icon": item["weather"][0]["icon"]
                            }
                            for item in data["list"][:days * 8]
                        ]
                    }
                else:
                    return {"error": f"API error: {response.status_code}"}
                    
        except Exception as e:
            return {"error": str(e)}
    
    def _get_demo_forecast(self, city: str, days: int) -> Dict:
        """Get demo forecast data."""
        from datetime import timedelta
        
        forecasts = []
        base_temp = 28
        
        for i in range(days):
            date = datetime.now() + timedelta(days=i)
            forecasts.append({
                "datetime": date.strftime("%Y-%m-%d"),
                "temp": base_temp + (i % 3),
                "description": ["sunny", "partly cloudy", "cloudy"][i % 3],
                "icon": ["01d", "02d", "04d"][i % 3]
            })
        
        return {
            "city": city,
            "forecast": forecasts,
            "demo": True
        }
