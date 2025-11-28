import openai
from typing import Dict, Any, Optional, Tuple
from .base import Strategy

class LLMStrategy(Strategy):
    def __init__(self, api_key: str, *args, **kwargs):
        super().__init__(*args, **kwargs)
        openai.api_key = api_key

    def evaluate_market(self, market: Dict[str, Any]) -> float:
        """Use LLM to estimate fair value."""
        question = market.get("question", "")
        prompt = f"Estimate the probability (0-1) that this statement is true: '{question}'. Respond with only a number."
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=10
            )
            prob = float(response.choices[0].message.content.strip())
            return max(0, min(1, prob))
        except Exception as e:
            print(f"LLM error: {e}")
            return 0.5

    def decide_trade(self, market: Dict[str, Any], current_price: float, fair_value: float) -> Optional[Tuple[str, float]]:
        """Same as simple, but with LLM fair value."""
        threshold = 0.1
        if current_price < fair_value - threshold:
            amount = min(self.max_risk_per_trade, 50)
            return ("YES", amount)
        elif current_price > fair_value + threshold:
            amount = min(self.max_risk_per_trade, 50)
            return ("NO", amount)
        return None