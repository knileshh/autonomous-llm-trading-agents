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
- **Async Communication**: Inter-agent messaging and coordination
- **Synthetic Market**: Realistic market simulation with dynamic pricing and events
- **Portfolio Management**: Real-time P&L tracking and risk constraints
- **Extensible Design**: Ready for LLM integration and live data feeds

## Installation

This project uses `uv` for dependency management:

```bash
# Install uv if you haven't already
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install project dependencies
uv sync

# Install with development dependencies
uv sync --extra dev

# Install with LLM integration dependencies
uv sync --extra llm
```

## Usage

Run the main simulation:

```bash
uv run python main.py
```

Run tests:

```bash
uv run pytest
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

- [ ] LLM integration (OpenAI API, Anthropic Claude)
- [ ] Live market data feeds
- [ ] Advanced visualization dashboard
- [ ] Machine learning-based market prediction
- [ ] Multi-market support
- [ ] Real-time risk monitoring
- [ ] Performance analytics and backtesting

## License

MIT License - see LICENSE file for details.
