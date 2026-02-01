import argparse
import logging
import os
from dotenv import load_dotenv

from bot.client import BinanceFuturesClient
from bot.orders import place_market_order, place_limit_order
from bot.validators import validate_side, validate_order_type, validate_price
from bot.logging_config import setup_logger

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")
BASE_URL = os.getenv("BINANCE_BASE_URL")

def main():
    setup_logger()

    if not API_KEY or not API_SECRET or not BASE_URL:
        raise RuntimeError("Missing BINANCE_* environment variables")

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        validate_side(args.side)
        validate_order_type(args.type)
        validate_price(args.type, args.price)

        client = BinanceFuturesClient(API_KEY, API_SECRET, BASE_URL)

        print("Order Request:")
        print(vars(args))

        if args.type == "MARKET":
            response = place_market_order(
                client.client, args.symbol, args.side, args.quantity
            )
        else:
            response = place_limit_order(
                client.client, args.symbol, args.side, args.quantity, args.price
            )

        logging.info(response)

        print("\nOrder Success")
        print("orderId:", response.get("orderId"))
        print("status:", response.get("status"))
        print("executedQty:", response.get("executedQty"))
        print("avgPrice:", response.get("avgPrice"))

    except Exception as e:
        logging.exception("Order failed")
        print("Order Failed:", str(e))

if __name__ == "__main__":
    main()
