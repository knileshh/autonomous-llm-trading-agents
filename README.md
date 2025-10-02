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

- **Modular Architecture**: Clean separation of concerns with dedicated modules
- **5-Stage Decision Pipeline**: Info gathering → Analysis → Strategy → Risk → Execution
- **Real LLM Integration**: Support for OpenAI (GPT-4o-mini) and Anthropic (Claude 3.5 Sonnet)
- **Modern Configuration**: Environment-based config with pydantic-settings
- **Async Communication**: Inter-agent messaging and coordination
- **Synthetic Market**: Realistic market simulation with dynamic pricing and events
- **Portfolio Management**: Real-time P&L tracking and configurable risk constraints
- **Extensible Design**: Plugin architecture for LLM providers and data sources
- **Type Safety**: Full type hints with mypy validation
- **Modern Python**: Python 3.10+ features, async/await throughout
- **Testing**: Comprehensive test suite with pytest and async support

## Installation

This project uses `uv` for fast, modern dependency management:

```bash
# Install uv if you haven't already (Windows PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Or on Unix/macOS
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install project dependencies
uv sync

# Install with development dependencies
uv sync --extra dev

# Install with LLM integration dependencies (OpenAI, Anthropic)
uv sync --extra llm

# Install everything
uv sync --all-extras
```

## Configuration

The project uses modern configuration management with `pydantic-settings`:

1. **Copy the example environment file:**
   ```bash
   cp .env.example .env
   ```

2. **Edit `.env` with your settings:**
   ```bash
   # Use mock LLM (no API key needed)
   LLM_PROVIDER=mock
   
   # Or use OpenAI
   LLM_PROVIDER=openai
   LLM_OPENAI_API_KEY=your_openai_api_key_here
   LLM_OPENAI_MODEL=gpt-4o-mini
   
   # Or use Anthropic Claude
   LLM_PROVIDER=anthropic
   LLM_ANTHROPIC_API_KEY=your_anthropic_api_key_here
   LLM_ANTHROPIC_MODEL=claude-3-5-sonnet-20241022
   ```

3. **Configure portfolio and simulation settings:**
   ```bash
   PORTFOLIO_INITIAL_CASH=1000000.0
   SIMULATION_DURATION=3600
   # ... see .env.example for all options
   ```

## Usage

### Quick Start

Run the main simulation with mock LLM (no API keys needed):

```bash
uv run python main.py
```

### With Real LLM Integration

```python
from src.llm_client import create_llm_client
from src.agents.trader_agent import TraderAgent
from src.config import get_config

# Load configuration
config = get_config()

# Create LLM client (uses provider from .env)
if config.llm.provider == "openai":
    llm = create_llm_client(
        provider="openai",
        api_key=config.llm.openai_api_key,
        model=config.llm.openai_model
    )
elif config.llm.provider == "anthropic":
    llm = create_llm_client(
        provider="anthropic",
        api_key=config.llm.anthropic_api_key,
        model=config.llm.anthropic_model
    )
else:
    llm = create_llm_client(provider="mock")

# Create agent with LLM
agent = TraderAgent(name="SmartTrader", llm_client=llm)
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
