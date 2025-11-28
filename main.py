import time
from bot.config import Config
from bot.market_fetcher import MarketFetcher
from bot.trader import Trader
from bot.logger import setup_logger
from strategy.simple_strategy import SimpleStrategy
from strategy.llm_strategy import LLMStrategy

logger = setup_logger()

def main():
    Config.validate()
    fetcher = MarketFetcher(Config.MANIFOLD_API_KEY)
    trader = Trader(Config.MANIFOLD_API_KEY, Config.BOT_USERNAME)

    # Choose strategy
    if Config.OPENAI_API_KEY:
        strategy = LLMStrategy(Config.OPENAI_API_KEY)
    else:
        strategy = SimpleStrategy()

    while True:
        markets = fetcher.fetch_markets_by_creator("MikhailTal")
        for market in markets:
            market_id = market["id"]
            current_price = market.get("probability", 0.5)  # Assuming binary
            fair_value = strategy.evaluate_market(market)
            trade_decision = strategy.decide_trade(market, current_price, fair_value)
            if trade_decision and strategy.can_trade(market_id):
                outcome, amount = trade_decision
                if trader.place_bet(market_id, outcome, amount):
                    strategy.record_trade(market_id, outcome, amount)
        time.sleep(60)  # Check every minute

if __name__ == "__main__":
    main()