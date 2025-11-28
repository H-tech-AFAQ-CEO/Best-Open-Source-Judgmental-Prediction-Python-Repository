import requests
import json
import csv
import os
from typing import Dict, Any, Optional
from datetime import datetime
from .config import Config
from .logger import setup_logger

logger = setup_logger()

class Trader:
    BASE_URL = "https://manifold.markets/api/v0"

    def __init__(self, api_key: str, bot_username: str, log_file: str = "trades.jsonl"):
        self.api_key = api_key
        self.bot_username = bot_username
        self.session = requests.Session()
        self.session.headers.update({"Authorization": f"Key {self.api_key}"})
        self.log_file = log_file
        self._ensure_log_file()

    def _ensure_log_file(self):
        if not os.path.exists(self.log_file):
            with open(self.log_file, 'w') as f:
                pass  # Create empty file

    def place_bet(self, contract_id: str, outcome: str, amount: float, limit_prob: Optional[float] = None) -> bool:
        """Place a bet on a market. For limit orders, use limit_prob."""
        try:
            data = {
                "contractId": contract_id,
                "outcome": outcome,
                "amount": amount,
            }
            if limit_prob is not None:
                data["limitProb"] = limit_prob

            response = self.session.post(f"{self.BASE_URL}/bet", json=data)
            response.raise_for_status()
            bet_result = response.json()
            self._log_trade(bet_result)
            logger.info(f"Placed bet: {bet_result}")
            return True
        except requests.RequestException as e:
            logger.error(f"Error placing bet: {e}")
            return False

    def _log_trade(self, bet_data: Dict[str, Any]):
        """Log trade to JSONL file."""
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "bet": bet_data
        }
        with open(self.log_file, 'a') as f:
            json.dump(log_entry, f)
            f.write('\n')

    def get_pnl(self) -> float:
        """Calculate P&L from logged trades. Simplified: sum of amounts * (1 if YES else -1) or something. Actually, need to track positions."""
        # For simplicity, assume we track net position or something. Full P&L calculation would require market resolution, but since active, perhaps unrealized.
        # Placeholder: return 0
        return 0.0