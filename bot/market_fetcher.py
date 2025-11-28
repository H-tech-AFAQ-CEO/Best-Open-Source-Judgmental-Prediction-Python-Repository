import requests
from typing import List, Dict, Any
from .config import Config
from .logger import setup_logger

logger = setup_logger()

class MarketFetcher:
    BASE_URL = "https://manifold.markets/api/v0"

    def __init__(self, api_key: str):
        self.api_key = api_key
        self.session = requests.Session()
        self.session.headers.update({"Authorization": f"Key {self.api_key}"})

    def fetch_markets_by_creator(self, creator_username: str) -> List[Dict[str, Any]]:
        """Fetch all active markets created by the specified username."""
        try:
            response = self.session.get(f"{self.BASE_URL}/markets")
            response.raise_for_status()
            markets = response.json()
            filtered_markets = [m for m in markets if m.get("creatorUsername") == creator_username and m.get("isResolved") is False]
            logger.info(f"Fetched {len(filtered_markets)} active markets by {creator_username}")
            return filtered_markets
        except requests.RequestException as e:
            logger.error(f"Error fetching markets: {e}")
            return []