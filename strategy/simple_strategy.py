from typing import Dict, Any, Optional, Tuple
from .base import Strategy

class SimpleStrategy(Strategy):
    def evaluate_market(self, market: Dict[str, Any]) -> float:
        """Simple fair value: assume 0.5 for binary markets."""
        # In a real strategy, analyze question, etc.
        return 0.5

    def decide_trade(self, market: Dict[str, Any], current_price: float, fair_value: float) -> Optional[Tuple[str, float]]:
        """If current_price < fair_value - threshold, bet YES, else NO."""
        threshold = 0.1
        if current_price < fair_value - threshold:
            amount = min(self.max_risk_per_trade, 50)  # Cap at 50
            return ("YES", amount)
        elif current_price > fair_value + threshold:
            amount = min(self.max_risk_per_trade, 50)
            return ("NO", amount)
        return None