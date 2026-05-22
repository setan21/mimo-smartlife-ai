/**
 * MiMo SmartLife AI - Frontend Application
 * ==========================================
 * Real-time dashboard with AI chat, crypto tracking,
 * news aggregation, and personal finance management.
 */

// State
let websocket = null;
let currentSection = 'dashboard';

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    initNavigation();
    loadDashboard();
    connectWebSocket();
});

// Navigation
function initNavigation() {
    document.querySelectorAll('.nav-item').forEach(item => {
        item.addEventListener('click', (e) => {
            e.preventDefault();
            const section = item.dataset.section;
            switchSection(section);
        });
    });
}

function switchSection(section) {
    // Update nav
    document.querySelectorAll('.nav-item').forEach(item => {
        item.classList.remove('active');
        if (item.dataset.section === section) {
            item.classList.add('active');
        }
    });
    
    // Update sections
    document.querySelectorAll('.section').forEach(sec => {
        sec.classList.remove('active');
    });
    document.getElementById(section).classList.add('active');
    
    currentSection = section;
    
    // Load data for section
    switch (section) {
        case 'dashboard':
            loadDashboard();
            break;
        case 'crypto':
            loadCrypto();
            break;
        case 'news':
            loadNews();
            break;
        case 'chat':
            // Focus chat input
            document.getElementById('chatInput').focus();
            break;
    }
}

// Dashboard
async function loadDashboard() {
    try {
        // Load all dashboard data in parallel
        await Promise.all([
            loadPortfolio(),
            loadWeather(),
            loadMarketStats(),
            loadTasks()
        ]);
    } catch (error) {
        console.error('Error loading dashboard:', error);
    }
}

async function loadPortfolio() {
    try {
        const response = await fetch('/api/portfolio');
        const data = await response.json();
        
        document.getElementById('portfolioValue').textContent = 
            `$${data.total_value.toLocaleString('en-US', { minimumFractionDigits: 2 })}`;
        
        const changeEl = document.getElementById('portfolioChange');
        const change = data.total_change_24h;
        changeEl.textContent = `${change >= 0 ? '+' : ''}${change.toFixed(2)}% (24h)`;
        changeEl.className = `portfolio-change ${change >= 0 ? 'positive' : 'negative'}`;
        
        // Render assets
        const assetsHtml = data.assets.map(asset => `
            <div class="asset-item">
                <div class="asset-info">
                    <span class="asset-symbol">${asset.symbol}</span>
                    <span class="asset-name">${asset.name}</span>
                </div>
                <div class="asset-value">
                    <div class="asset-price">$${asset.value.toLocaleString('en-US', { minimumFractionDigits: 2 })}</div>
                    <div class="asset-change ${asset.change_24h >= 0 ? 'change-positive' : 'change-negative'}">
                        ${asset.change_24h >= 0 ? '+' : ''}${asset.change_24h.toFixed(2)}%
                    </div>
                </div>
            </div>
        `).join('');
        document.getElementById('portfolioAssets').innerHTML = assetsHtml;
        
    } catch (error) {
        console.error('Error loading portfolio:', error);
    }
}

async function loadWeather() {
    try {
        const response = await fetch('/api/weather/Jakarta');
        const data = await response.json();
        
        const weatherMain = document.getElementById('weatherMain');
        weatherMain.innerHTML = `
            <span class="weather-temp">${data.temp}°C</span>
            <span class="weather-desc">${data.description}</span>
        `;
        
        const weatherDetails = document.getElementById('weatherDetails');
        weatherDetails.innerHTML = `
            <div class="weather-item">
                <span>Humidity</span>
                <span>${data.humidity}%</span>
            </div>
            <div class="weather-item">
                <span>Wind</span>
                <span>${data.wind_speed} m/s</span>
            </div>
            <div class="weather-item">
                <span>Feels Like</span>
                <span>${data.feels_like}°C</span>
            </div>
        `;
        
    } catch (error) {
        console.error('Error loading weather:', error);
    }
}

async function loadMarketStats() {
    try {
        const response = await fetch('/api/crypto/prices');
        const data = await response.json();
        
        const topCoins = data.coins.slice(0, 5);
        const statsHtml = topCoins.map(coin => `
            <div class="market-stat">
                <span class="market-stat-label">${coin.symbol}</span>
                <span class="market-stat-value ${coin.change_24h >= 0 ? 'change-positive' : 'change-negative'}">
                    $${coin.price.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
                    (${coin.change_24h >= 0 ? '+' : ''}${coin.change_24h.toFixed(2)}%)
                </span>
            </div>
        `).join('');
        
        document.getElementById('marketStats').innerHTML = statsHtml;
        
    } catch (error) {
        console.error('Error loading market stats:', error);
    }
}

async function loadTasks() {
    try {
        const response = await fetch('/api/tasks');
        const data = await response.json();
        
        const tasksHtml = data.tasks.map(task => `
            <div class="task-item ${task.done ? 'done' : ''}">
                <div class="task-checkbox ${task.done ? 'checked' : ''}" onclick="toggleTask(${task.id})">
                    ${task.done ? '✓' : ''}
                </div>
                <span class="task-title">${task.title}</span>
                <span class="task-priority ${task.priority}">${task.priority}</span>
            </div>
        `).join('');
        
        document.getElementById('tasksList').innerHTML = tasksHtml;
        
    } catch (error) {
        console.error('Error loading tasks:', error);
    }
}

// Crypto
async function loadCrypto() {
    try {
        const response = await fetch('/api/crypto/prices');
        const data = await response.json();
        
        const tableBody = document.getElementById('cryptoTableBody');
        tableBody.innerHTML = data.coins.map((coin, index) => `
            <tr>
                <td>${index + 1}</td>
                <td>
                    <div class="coin-info">
                        <img src="${coin.image}" alt="${coin.symbol}" class="coin-icon">
                        <div>
                            <div class="coin-name">${coin.name}</div>
                            <div class="coin-symbol">${coin.symbol}</div>
                        </div>
                    </div>
                </td>
                <td>$${coin.price.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 6 })}</td>
                <td class="${coin.change_24h >= 0 ? 'change-positive' : 'change-negative'}">
                    ${coin.change_24h >= 0 ? '+' : ''}${coin.change_24h.toFixed(2)}%
                </td>
                <td class="${coin.change_7d >= 0 ? 'change-positive' : 'change-negative'}">
                    ${coin.change_7d >= 0 ? '+' : ''}${(coin.change_7d || 0).toFixed(2)}%
                </td>
                <td>$${formatLargeNumber(coin.volume_24h)}</td>
                <td>$${formatLargeNumber(coin.market_cap)}</td>
            </tr>
        `).join('');
        
    } catch (error) {
        console.error('Error loading crypto:', error);
    }
}

// News
async function loadNews() {
    try {
        const category = document.getElementById('newsCategory').value;
        const response = await fetch(`/api/news?category=${category}`);
        const data = await response.json();
        
        const newsGrid = document.getElementById('newsGrid');
        newsGrid.innerHTML = data.articles.map(article => `
            <div class="news-card">
                <div class="news-meta">
                    <span class="news-source">${article.source}</span>
                    <span class="news-sentiment ${article.sentiment}">${article.sentiment}</span>
                </div>
                <h3 class="news-title">${article.title}</h3>
                <p class="news-summary">${article.summary}</p>
                <div class="news-time">${formatTime(article.timestamp)}</div>
            </div>
        `).join('');
        
    } catch (error) {
        console.error('Error loading news:', error);
    }
}

// WebSocket
function connectWebSocket() {
    const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
    websocket = new WebSocket(`${protocol}//${window.location.host}/ws/chat`);
    
    websocket.onopen = () => {
        console.log('WebSocket connected');
    };
    
    websocket.onmessage = (event) => {
        const data = JSON.parse(event.data);
        
        switch (data.type) {
            case 'message':
                addMessage(data.content, 'assistant');
                break;
            case 'typing':
                if (data.status) {
                    showTypingIndicator();
                } else {
                    hideTypingIndicator();
                }
                break;
            case 'crypto_update':
                // Update crypto prices silently
                if (currentSection === 'crypto') {
                    updateCryptoPrices(data.data);
                }
                break;
        }
    };
    
    websocket.onclose = () => {
        console.log('WebSocket disconnected, reconnecting...');
        setTimeout(connectWebSocket, 3000);
    };
    
    websocket.onerror = (error) => {
        console.error('WebSocket error:', error);
    };
}

// Chat
function handleKeyPress(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
}

function sendMessage() {
    const input = document.getElementById('chatInput');
    const message = input.value.trim();
    
    if (!message) return;
    
    // Add user message
    addMessage(message, 'user');
    
    // Send to WebSocket
    if (websocket && websocket.readyState === WebSocket.OPEN) {
        websocket.send(JSON.stringify({ message }));
    }
    
    // Clear input
    input.value = '';
}

function addMessage(content, role) {
    const messagesContainer = document.getElementById('chatMessages');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${role}`;
    messageDiv.innerHTML = `<div class="message-content">${content}</div>`;
    messagesContainer.appendChild(messageDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function showTypingIndicator() {
    const messagesContainer = document.getElementById('chatMessages');
    const typingDiv = document.createElement('div');
    typingDiv.id = 'typingIndicator';
    typingDiv.className = 'message assistant';
    typingDiv.innerHTML = `
        <div class="typing-indicator">
            <div class="typing-dot"></div>
            <div class="typing-dot"></div>
            <div class="typing-dot"></div>
        </div>
    `;
    messagesContainer.appendChild(typingDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function hideTypingIndicator() {
    const typingDiv = document.getElementById('typingIndicator');
    if (typingDiv) {
        typingDiv.remove();
    }
}

// Utilities
function formatLargeNumber(num) {
    if (num >= 1e9) {
        return (num / 1e9).toFixed(2) + 'B';
    } else if (num >= 1e6) {
        return (num / 1e6).toFixed(2) + 'M';
    } else if (num >= 1e3) {
        return (num / 1e3).toFixed(2) + 'K';
    }
    return num.toFixed(2);
}

function formatTime(isoString) {
    const date = new Date(isoString);
    const now = new Date();
    const diff = (now - date) / 1000 / 60; // minutes
    
    if (diff < 60) {
        return `${Math.floor(diff)} minutes ago`;
    } else if (diff < 1440) {
        return `${Math.floor(diff / 60)} hours ago`;
    } else {
        return `${Math.floor(diff / 1440)} days ago`;
    }
}

function updateCryptoPrices(data) {
    // Update crypto table if visible
    if (data.coins) {
        const rows = document.querySelectorAll('#cryptoTableBody tr');
        rows.forEach((row, index) => {
            if (data.coins[index]) {
                const coin = data.coins[index];
                const priceCell = row.cells[2];
                if (priceCell) {
                    priceCell.textContent = `$${coin.price.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 6 })}`;
                }
            }
        });
    }
}

async function refreshAll() {
    document.getElementById('lastUpdate').textContent = 'Updating...';
    await loadDashboard();
    document.getElementById('lastUpdate').textContent = 'Updated just now';
}
