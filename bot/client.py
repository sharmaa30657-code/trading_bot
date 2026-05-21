import os
from dotenv import load_dotenv
from binance.client import Client
from binance.exceptions import BinanceAPIException
from bot.logging_config import setup_logger

# Load API keys from .env file
load_dotenv()

logger = setup_logger()

def get_client():
    api_key = os.getenv("API_KEY")
    secret_key = os.getenv("SECRET_KEY")

    if not api_key or not secret_key:
        raise ValueError("API_KEY or SECRET_KEY missing in .env file.")

    try:
        # Connect to Binance Futures Testnet
        client = Client(
            api_key=api_key,
            api_secret=secret_key,
            testnet=True
        )
        # Override base URL to futures testnet
        client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

        logger.info("Successfully connected to Binance Futures Testnet.")
        return client

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e.message}")
        raise

    except Exception as e:
        logger.error(f"Connection failed: {str(e)}")
        raise