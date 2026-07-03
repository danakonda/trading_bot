from binance.client import Client
from dotenv import load_dotenv
import os

from bot.logging_config import setup_logger

load_dotenv()
logger = setup_logger()


def get_client():
    api_key = os.getenv("API_KEY")
    api_secret = os.getenv("API_SECRET")

    if not api_key or not api_secret:
        logger.error("API key or API secret not found in .env")
        raise ValueError("Missing API credentials")

    try:
        client = Client(api_key, api_secret, testnet=True)

        # Correct Futures Testnet endpoint
        client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

        logger.info("Connected to Binance Futures Testnet")
        return client

    except Exception as e:
        logger.exception(f"Failed to create Binance client: {e}")
        raise