# 🤖 Trading Bot — Binance Futures Testnet

A Python CLI application to place Market and Limit orders on Binance Futures Testnet (USDT-M).

---

## Project Structure
trading_bot/
├── bot/
│   ├── init.py
│   ├── client.py          # Binance API connection
│   ├── orders.py          # Order placement logic
│   ├── validators.py      # Input validation
│   └── logging_config.py  # Logging setup
├── cli.py                 # CLI entry point
├── requirements.txt       # Dependencies
├── .env                   # API keys (not committed)
└── README.md
---

## Setup

### 1. Clone the Repository
### 2. Install Dependencies
### 3. Configure API Keys

Create a `.env` file in the root folder:
Get your API keys from: https://testnet.binancefuture.com

---

## How to Run

### Place a MARKET BUY order
### Place a MARKET SELL order
### Place a LIMIT BUY order
### Place a LIMIT BUY order
---

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| --symbol | Yes | Trading pair e.g. BTCUSDT, ETHUSDT |
| --side | Yes | BUY or SELL |
| --type | Yes | MARKET or LIMIT |
| --quantity | Yes | Amount to trade e.g. 0.01 |
| --price | Only for LIMIT | Target price e.g. 60000 |

## Supported Symbols
- BTCUSDT
- ETHUSDT
- BNBUSDT
- SOLUSDT
- XRPUSDT

---

## Logging

All activity is logged to `logs/trading_bot.log`:
- Every API request and response
- Validation errors
- Connection issues

---

## Assumptions
- Uses Binance Futures Testnet only — no real money
- LIMIT orders use GTC (Good Till Cancelled) by default
- Minimum quantity follows Binance testnet rules

---

## Requirements
- Python 3.x
- python-binance
- requests
- httpx
- python-dotenv
