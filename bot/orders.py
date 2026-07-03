from binance.exceptions import BinanceAPIException
from bot.client import get_client
from bot.logging_config import setup_logger

logger = setup_logger()


def place_order(symbol, side, order_type, quantity, price=None):
    client = get_client()

    logger.info(
        f"Request -> Symbol={symbol}, Side={side}, Type={order_type}, Quantity={quantity}, Price={price}"
    )

    try:
        if order_type.upper() == "MARKET":
            response = client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type=order_type.upper(),
                quantity=quantity,
            )
        else:
            response = client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type=order_type.upper(),
                quantity=quantity,
                price=price,
                timeInForce="GTC",
            )

        logger.info("Order placed successfully")
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e}")
        return {
            "success": False,
            "error": str(e),
        }

    except Exception as e:
        logger.exception(f"Unexpected Error: {e}")
        return {
            "success": False,
            "error": str(e),
        }