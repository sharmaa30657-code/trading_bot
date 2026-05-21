from binance.exceptions import BinanceAPIException
from bot.logging_config import setup_logger

logger = setup_logger()

def place_market_order(client, symbol, side, quantity):
    logger.info(f"Placing MARKET order | Symbol: {symbol} | Side: {side} | Quantity: {quantity}")
    
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )
        
        logger.info(f"MARKET order placed successfully | OrderID: {order['orderId']} | Status: {order['status']}")
        return order

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e.message}")
        raise

    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        raise


def place_limit_order(client, symbol, side, quantity, price):
    logger.info(f"Placing LIMIT order | Symbol: {symbol} | Side: {side} | Quantity: {quantity} | Price: {price}")
    
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"   # GTC = Good Till Cancelled
        )
        
        logger.info(f"LIMIT order placed successfully | OrderID: {order['orderId']} | Status: {order['status']}")
        return order

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e.message}")
        raise

    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        raise


def print_order_summary(order):
    print("\n" + "="*50)
    print("        ORDER SUMMARY")
    print("="*50)
    print(f"  Order ID     : {order.get('orderId')}")
    print(f"  Symbol       : {order.get('symbol')}")
    print(f"  Side         : {order.get('side')}")
    print(f"  Type         : {order.get('type')}")
    print(f"  Quantity     : {order.get('origQty')}")
    print(f"  Price        : {order.get('price', 'MARKET PRICE')}")
    print(f"  Status       : {order.get('status')}")
    print(f"  Executed Qty : {order.get('executedQty')}")
    print(f"  Avg Price    : {order.get('avgPrice', 'N/A')}")
    print("="*50 + "\n")