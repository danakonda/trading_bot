from decimal import Decimal
VALID_SIDES={"BUY","SELL"}
VALID_ORDER_TYPES={"MARKET","LIMIT"}
def validate_symbol(symbol:str)->str:
    """validate trading symbol."""
    symbol=symbol.upper().strip()
    if len(symbol)<6:
        raise ValueError("invalid training symbol.")
    return symbol
def validate_side(side:str)->str:
    """validate order side"""
    side=side.upper().strip()
    if side not in VALID_SIDES:
        raise ValueError("side msut be buy or sell")
    
    return side
def validate_order_type(order_type:str)->str:
    """validate order type"""
    order_type=order_type.upper().strip()
    if order_type not in VALID_ORDER_TYPES:
        raise ValueError("Order type must be MArker or Limit.")
    return order_type
def validate_quantity(quantity):
    """validate quantity"""
    try:
        qty=Decimal(str(quantity))
        if qty<=0:
            raise ValueError
        return float(qty)
    except Exception:
        raise ValueError("Quantity must be a positive number")
def validate_price(price):
    """validate price"""
    try:
        pr=Decimal(str(price))
        if pr<=0:
            raise ValueError
        return float(pr)
    except Exception:
        raise ValueError("Price must be a positive number.")