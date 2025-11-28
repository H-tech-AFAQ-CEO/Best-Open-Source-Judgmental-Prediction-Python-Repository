from typing import List, Dict, Any
from strategy.base import Strategy
from bot.trader import Trader

class Backtester:
    def __init__(self, strategy: Strategy, initial_balance: float = 1000):
        self.strategy = strategy
        self.balance = initial_balance
        self.trades = []

    def run(self, markets: List[Dict[str, Any]]):
        for market in markets:
            market_id = market["id"]
            current_price = market.get("probability", 0.5)
            fair_value = self.strategy.evaluate_market(market)
            trade_decision = self.strategy.decide_trade(market, current_price, fair_value)
            if trade_decision and self.strategy.can_trade(market_id):
                outcome, amount = trade_decision
                # Simulate trade
                self.trades.append({"market_id": market_id, "outcome": outcome, "amount": amount, "price": current_price})
                self.strategy.record_trade(market_id, outcome, amount)
                # Assume loss for simplicity, or calculate based on resolution
                self.balance -= amount  # Placeholder

    def get_pnl(self) -> float:
        return self.balance - 1000