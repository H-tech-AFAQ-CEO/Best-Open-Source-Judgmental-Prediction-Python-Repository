from abc import ABC, abstractmethod
from typing import Dict, Any, Optional, Tuple
from datetime import datetime, timedelta

class Strategy(ABC):
    def __init__(self, max_risk_per_trade: float = 100, cooldown_minutes: int = 5):
        self.max_risk_per_trade = max_risk_per_trade
        self.cooldown_minutes = cooldown_minutes
        self.last_trade_time: Optional[datetime] = None
        self.trade_memory: Dict[str, Any] = {}  # market_id to last action

    @abstractmethod
    def evaluate_market(self, market: Dict[str, Any]) -> float:
        """Evaluate the market and return a fair value estimate (0-1)."""
        pass

    @abstractmethod
    def decide_trade(self, market: Dict[str, Any], current_price: float, fair_value: float) -> Optional[Tuple[str, float]]:
        """Decide on a trade: (outcome, amount) or None."""
        pass

    def can_trade(self, market_id: str) -> bool:
        """Check cooldown and risk limits."""
        now = datetime.utcnow()
        if self.last_trade_time and (now - self.last_trade_time) < timedelta(minutes=self.cooldown_minutes):
            return False
        # Additional risk checks can be added
        return True

    def record_trade(self, market_id: str, outcome: str, amount: float):
        """Record the trade in memory."""
        self.last_trade_time = datetime.utcnow()
        self.trade_memory[market_id] = {"outcome": outcome, "amount": amount, "time": self.last_trade_time}