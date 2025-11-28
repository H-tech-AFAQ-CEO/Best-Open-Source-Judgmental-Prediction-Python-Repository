# Manifold Markets Trading Bot

A clean, modular Python bot for automated trading on Manifold Markets, focusing on markets created by MikhailTal.

## Features

- Fetches and trades only on markets by MikhailTal
- Modular strategy system with base class
- Simple and LLM-powered strategies
- Risk management and cooldowns
- Local trade logging (JSONL)
- Backtesting support
- Type hints and error handling

## Installation

1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and fill in your API keys.

## Configuration

- `MANIFOLD_API_KEY`: Your Manifold API key
- `BOT_USERNAME`: Bot account username
- `OPENAI_API_KEY`: Optional for LLM strategy

## Running

- Live trading: `python main.py`
- Backtesting: Modify `backtest.py` and run `python backtest.py`

## Strategies

- `SimpleStrategy`: Basic threshold-based trading
- `LLMStrategy`: Uses OpenAI for fair value estimation

## Improvements over manifoldbot

- Cleaner architecture with separation of concerns
- Full type hints
- Better error handling with logging
- Modular strategies
- Optional LLM integration
- Backtesting mode

## Pull Request

This codebase is designed to be PR-ready for microprediction/manifoldbot with the above improvements.