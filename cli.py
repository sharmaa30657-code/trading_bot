import argparse
from bot.client import get_client
from bot.validators import validate_all
from bot.orders import place_market_order, place_limit_order, print_order_summary
from bot.logging_config import setup_logger

logger = setup_logger()

def main():
    # Set up CLI arguments
    parser = argparse.ArgumentParser(
        description="🤖 Trading Bot — Binance Futures Testnet"
    )

    parser.add_argument("--symbol",     required=True,  help="Trading pair e.g. BTCUSDT")
    parser.add_argument("--side",       required=True,  help="BUY or SELL")
    parser.add_argument("--type",       required=True,  help="MARKET or LIMIT")
    parser.add_argument("--quantity",   required=True,  help="Amount to trade e.g. 0.01")
    parser.add_argument("--price",      required=False, help="Price for LIMIT orders only")

    args = parser.parse_args()

    try:
        # Step 1 — Validate all inputs
        symbol, side, order_type, quantity, price = validate_all(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        # Step 2 — Connect to Binance
        client = get_client()

        # Step 3 — Place order based on type
        print(f"\n📤 Placing {order_type} order on Binance Futures Testnet...")

        if order_type == "MARKET":
            order = place_market_order(client, symbol, side, quantity)
        else:
            order = place_limit_order(client, symbol, side, quantity, price)

        # Step 4 — Print result
        print_order_summary(order)
        print("✅ Order placed successfully!")

    except ValueError as e:
        logger.error(f"Validation Error: {str(e)}")
        print(f"\n❌ Input Error: {str(e)}")

    except Exception as e:
        logger.error(f"Failed to place order: {str(e)}")
        print(f"\n❌ Error: {str(e)}")


if __name__ == "__main__":
    main()