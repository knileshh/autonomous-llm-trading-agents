# LLM-Powered Autonomous Trading Agents

This project implements a simulation and evaluation framework for LLM-powered autonomous trading agents operating in a synthetic market environment.

## Project Structure

```
llm_trading_agents/
├── src/
│   ├── __init__.py
│   ├── agent_manager.py          # Agent lifecycle management
│   ├── market_simulator.py       # Synthetic market simulation
│   ├── data_services.py          # Market data management
│   ├── portfolio_manager.py      # Portfolio tracking and P&L
│   ├── communication_hub.py      # Inter-agent communication
│   └── agents/
│       ├── __init__.py
│       ├── base_agent.py         # Base agent class
│       ├── trader_agent.py       # Trading agent implementation
│       ├── research_analyst.py   # Research analysis agent
│       ├── risk_manager.py       # Risk management agent
│       └── market_monitor.py     # Market monitoring agent
├── tests/                        # Unit tests
├── main.py                       # Main simulation runner
├── pyproject.toml               # Project dependencies
└── README.md                    # This file
```

## Features

- Modular architecture with clear separation of concerns
- 5-stage decision pipeline: Info gathering → Analysis → Strategy → Risk → Execution
- Real LLM integration: OpenAI, Anthropic, and OpenRouter (multi-model gateway)
- Modern configuration: TOML + .env (secrets only) using pydantic-settings v2
- Async communication for agent coordination
- Synthetic market with dynamic pricing and events
- Portfolio management with real-time P&L and risk constraints
- Extensible design for LLM providers and data sources
- Type safety with mypy-compatible hints
- Modern Python (3.10+) with async/await
- Comprehensive pytest test suite

## Installation

This project uses `uv` for fast, modern dependency management:

- Windows PowerShell:
   - Install uv: powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
   - Sync deps: uv sync
- macOS/Linux:
   - Install uv: curl -LsSf https://astral.sh/uv/install.sh | sh
   - Sync deps: uv sync

Optional extras:
- Development tools: uv sync --extra dev
- OpenAI/Anthropic SDKs: uv sync --extra llm
- All extras: uv sync --all-extras

## Configuration

We use a clean split between non-secrets and secrets:

- Non-secrets: config/settings.toml (checked into git)
- Local overrides: config/settings.local.toml (gitignored)
- Secrets only: .env (API keys)

Steps:

1) Copy and edit secrets

- Windows PowerShell: Copy-Item .env.example .env
- macOS/Linux: cp .env.example .env

Then open .env and set only your secret(s):

```
# If using OpenRouter (recommended default)
LLM__OPENROUTER_API_KEY=sk-or-v1-...

# If using OpenAI / Anthropic instead
# LLM__OPENAI_API_KEY=sk-...
# LLM__ANTHROPIC_API_KEY=sk-ant-...
```

2) Choose provider and adjust non-secrets

Edit config/settings.toml (or create config/settings.local.toml) and set:

```
[llm]
provider = "openrouter"   # mock | openrouter | openai | anthropic
openrouter_model = "google/gemini-2.5-flash-lite-preview-09-2025"
openrouter_site_url = "https://example.com"
openrouter_app_name = "LLM Trading Agents"

[simulation]
rounds = 5
trading_symbols = ["AAPL", "GOOGL", "MSFT", "TSLA", "AMZN"]
```

Notes:
- Provider is configured in TOML, not in .env.
- Only API keys belong in .env (nested names like LLM__OPENROUTER_API_KEY).
- Local overrides file config/settings.local.toml is ignored by git and merged at load time.

## Usage

Typical entrypoint is `main.py`, which will:
- Load config from TOML + .env via AppConfig
- Initialize the LLM client (falls back to mock if a key is missing)
- Spin up the market simulator, agents, and run N rounds

Minimal code examples:

```python
from src.config import get_config
from src.llm_client import create_llm_client

config = get_config()

# Create an LLM client based on provider in config; secrets come from .env
llm = create_llm_client(config)

# Access other settings
print(config.simulation.rounds)
print(config.llm.provider)
```


## TODO and Status

What’s done (Oct 2025):
- [x] Centralized configuration with pydantic-settings v2
- [x] Secrets in .env only; non-secrets in TOML (config/settings.toml)
- [x] Local overrides via config/settings.local.toml (gitignored)
- [x] OpenRouter integration with HTTP-Referer and X-Title headers
- [x] Rich-based terminal UI dependency declared
- [x] main.py reads rounds/symbols from config
- [x] Safe fallback to MockLLM if provider key is missing

Recommended next steps:
- [ ] Add Dockerfile and compose with secrets mounts
- [ ] Wire CI (lint, typecheck, tests)
- [ ] Optional FastAPI endpoint to run simulations headlessly
- [ ] Config schema docs and validation tests
```

### Run Tests

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=src --cov-report=html

# Run specific test file
uv run pytest tests/test_agents.py -v

# Run tests matching a pattern
uv run pytest -k "trader" -v
```

### Code Quality

```bash
# Format code with Black
uv run black src/ tests/

# Sort imports with isort
uv run isort src/ tests/

# Lint with Ruff (modern, fast linter)
uv run ruff check src/ tests/

# Type check with mypy
uv run mypy src/
```

## Development

The project follows clean code principles with:
- Type hints throughout
- Async/await for concurrent operations
- Comprehensive logging
- Unit test coverage
- Black code formatting
- Import sorting with isort

## Future Enhancements

- [x] LLM integration (OpenAI, Anthropic) - **Completed Oct 2025**
- [x] Modern configuration management - **Completed Oct 2025**
- [x] Pydantic v2 compatibility - **Completed Oct 2025**
- [ ] Live market data feeds (Alpha Vantage, Yahoo Finance)
- [ ] Advanced visualization dashboard (Plotly, Streamlit)
- [ ] LangChain integration for advanced prompting
- [ ] Machine learning-based market prediction
- [ ] Multi-market support (stocks, crypto, forex)
- [ ] Real-time risk monitoring dashboard
- [ ] Performance analytics and backtesting engine
- [ ] Database integration (PostgreSQL, TimescaleDB)
- [ ] REST API for external integration
- [ ] WebSocket support for real-time updates
- [ ] Docker containerization
- [ ] Kubernetes deployment configurations

## License

MIT License - see LICENSE file for details.
