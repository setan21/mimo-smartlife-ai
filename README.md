# 🤖 MiMo SmartLife AI

**AI-Powered Personal Life Assistant powered by Xiaomi MiMo**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11+-green.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-teal.svg)](https://fastapi.tiangolo.com)
[![Xiaomi MiMo](https://img.shields.io/badge/Xiaomi-MiMo-orange.svg)](https://platform.xiaomimimo.com)

---

## 📖 About

MiMo SmartLife AI is a comprehensive personal life assistant that leverages the power of **Xiaomi MiMo** AI model to provide intelligent, real-time assistance for modern life management.

### ✨ Features

| Feature | Description |
|---------|-------------|
| 🤖 **AI Chat** | Conversational AI powered by MiMo model for personalized assistance |
| 📊 **Crypto Tracker** | Real-time cryptocurrency prices with AI-powered analysis |
| 💰 **Portfolio Dashboard** | Personal finance tracking and visualization |
| 📰 **News Aggregator** | AI-summarized news from multiple sources |
| 🌤️ **Weather Integration** | Real-time weather data and forecasts |
| ✅ **Task Manager** | Smart task organization with AI prioritization |
| 🔄 **WebSocket Updates** | Real-time data streaming without page refresh |

### 🎯 Why MiMo SmartLife AI?

In today's fast-paced world, managing personal finances, staying informed about markets, and keeping up with daily tasks can be overwhelming. MiMo SmartLife AI combines multiple essential tools into one intelligent platform:

1. **Unified Dashboard**: All your personal data in one beautiful interface
2. **AI-Powered Insights**: MiMo model analyzes your crypto portfolio and news
3. **Real-Time Updates**: WebSocket technology for instant data refresh
4. **Modern Design**: Dark theme with responsive layout for all devices
5. **Privacy-First**: Your data stays on your server

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    MiMo SmartLife AI                        │
├─────────────────────────────────────────────────────────────┤
│  Frontend (HTML/CSS/JS)                                      │
│  ├── Dark Theme Dashboard                                    │
│  ├── Real-time WebSocket Connection                          │
│  └── Responsive Design                                       │
├─────────────────────────────────────────────────────────────┤
│  Backend (Python FastAPI)                                    │
│  ├── REST API Endpoints                                      │
│  ├── WebSocket Handler                                       │
│  └── Background Tasks                                        │
├─────────────────────────────────────────────────────────────┤
│  Services                                                    │
│  ├── MiMo Client (AI Chat & Analysis)                        │
│  ├── Crypto Tracker (CoinGecko API)                          │
│  ├── Weather Service (OpenWeatherMap)                         │
│  └── News Aggregator (Multiple Sources)                       │
└─────────────────────────────────────────────────────────────┘
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Xiaomi MiMo API Key (optional for demo mode)

### Installation

```bash
# Clone repository
git clone https://github.com/setan21/mimo-smartlife-ai.git
cd mimo-smartlife-ai

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or: venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Configure environment (optional)
echo "MIMO_API_KEY=your_api_key_here" > .env
echo "WEATHER_API_KEY=your_weather_key_here" >> .env

# Run application
python app.py
```

### Access

Open your browser and navigate to:
```
http://localhost:8000
```

---

## 📱 Features Demo

### 🤖 AI Chat

Chat with MiMo-powered AI assistant for:
- Crypto market analysis
- Investment insights
- News summaries
- General questions

```
User: What's the current BTC trend?
MiMo: Based on recent price action, BTC shows bullish momentum 
with support at $65,000 and resistance at $70,000. Volume is 
increasing, suggesting potential breakout.
```

### 📊 Crypto Tracker

Real-time tracking for top 10 cryptocurrencies:
- Price updates every 30 seconds
- 24h and 7d price changes
- Volume and market cap data
- AI-powered trend analysis

### 📰 News Feed

Aggregated news with AI sentiment analysis:
- Bullish/Bearish/Neutral indicators
- Category filtering (Crypto, Tech, Finance)
- AI-generated summaries

### 🌤️ Weather

Current weather and forecasts:
- Temperature, humidity, wind
- 5-day forecast
- Location-based updates

---

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `MIMO_API_KEY` | Xiaomi MiMo API key | No (demo mode) |
| `MIMO_BASE_URL` | MiMo API base URL | No (default: official) |
| `WEATHER_API_KEY` | OpenWeatherMap API key | No (demo data) |

### API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Main dashboard |
| `/api/crypto/prices` | GET | Current crypto prices |
| `/api/crypto/history/{symbol}` | GET | Price history |
| `/api/weather/{city}` | GET | Weather data |
| `/api/news` | GET | News articles |
| `/api/portfolio` | GET | Portfolio data |
| `/api/tasks` | GET | Task list |
| `/ws/chat` | WebSocket | AI chat |

---

## 🎨 Screenshots

### Dashboard
![Dashboard](https://via.placeholder.com/800x600/0a0a0f/6366f1?text=Dashboard+Preview)

### AI Chat
![AI Chat](https://via.placeholder.com/800x600/0a0a0f/8b5cf6?text=AI+Chat+Preview)

### Crypto Tracker
![Crypto Tracker](https://via.placeholder.com/800x600/0a0a0f/22c55e?text=Crypto+Preview)

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| **Backend** | Python, FastAPI, Uvicorn |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript |
| **AI Model** | Xiaomi MiMo (mimo-v2-omni) |
| **Crypto Data** | CoinGecko API |
| **Weather** | OpenWeatherMap API |
| **Real-time** | WebSocket |
| **Caching** | cachetools (in-memory) |

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- [Xiaomi MiMo](https://platform.xiaomimimo.com) for the amazing AI model
- [CoinGecko](https://www.coingecko.com) for free crypto data API
- [FastAPI](https://fastapi.tiangolo.com) for the excellent web framework

---

## 📞 Contact

- GitHub: [@setan21](https://github.com/setan21)
- Twitter: [@cranberies25199](https://twitter.com/cranberies25199)

---

<div align="center">
  <sub>Built with ❤️ for Xiaomi MiMo 100T Token Creator Incentive Program</sub>
</div>
