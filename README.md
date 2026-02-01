# Binance Futures Testnet Trading Bot

## Setup
- Python 3.9+
- Create Binance Futures Testnet account
- Generate API keys

## Install
```bash
pip install -r requirements.txt

Configure

Edit cli.py and set:

API_KEY

API_SECRET

Run Examples
Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 45000

Logs

Logs are stored in logs/bot.log
Includes API requests, responses, and errors.

Assumptions

USDT-M Futures only

Testnet environment



Note:
Binance Futures Testnet has limited liquidity.
Market orders may remain in NEW state until matched.
