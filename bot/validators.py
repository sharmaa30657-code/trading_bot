VALID_SYMBOLS = ["BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT", "XRPUSDT"]
VALID_SIDES = ["BUY", "SELL"]
VALID_ORDER_TYPES = ["MARKET", "LIMIT"]

def validate_symbol(symbol):
    symbol = symbol.upper()
    if symbol not in VALID_SYMBOLS:
        raise ValueError(f"Invalid symbol '{symbol}'. Choose from: {VALID_SYMBOLS}")
    return symbol

def validate_side(side):
    side = side.upper()
    if side not in VALID_SIDES:
        raise ValueError(f"Invalid side '{side}'. Choose BUY or SELL.")
    return side

def validate_order_type(order_type):
    order_type = order_type.upper()
    if order_type not in VALID_ORDER_TYPES:
        raise ValueError(f"Invalid order type '{order_type}'. Choose MARKET or LIMIT.")
    return order_type

def validate_quantity(quantity):
    try:
        quantity = float(quantity)
    except ValueError:
        raise ValueError(f"Invalid quantity '{quantity}'. Must be a number.")
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0.")
    return quantity

def validate_price(price, order_type):
    # Price is only required for LIMIT orders
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")
        try:
            price = float(price)
        except ValueError:
            raise ValueError(f"Invalid price '{price}'. Must be a number.")
        if price <= 0:
            raise ValueError("Price must be greater than 0.")
    return price

def validate_all(symbol, side, order_type, quantity, price=None):
    symbol = validate_symbol(symbol)
    side = validate_side(side)
    order_type = validate_order_type(order_type)
    quantity = validate_quantity(quantity)
    price = validate_price(price, order_type)
    return symbol, side, order_type, quantity, price