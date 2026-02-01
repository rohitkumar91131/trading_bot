from binance.client import Client

class BinanceFuturesClient:
    def __init__(self, api_key, api_secret, base_url):
        self.client = Client(api_key, api_secret)
        self.client.FUTURES_URL = base_url
