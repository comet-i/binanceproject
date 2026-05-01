import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

class BinanceClient:
    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")
        
        if not self.api_key or not self.api_secret:
            raise ValueError("API Credentials missing in environment variables.")
        
        # testnet=True points to https://testnet.binancefuture.com
        self.client = Client(self.api_key, self.api_secret, testnet=True)

    def get_futures_client(self):
        return self.client