# CHANGELOG

## Version 0.2.0 (October 2025) - Modern Standards Update

### Major Updates

#### 1. **Pydantic V2 Compatibility** ✅
- Updated all models to use Pydantic v2 conventions
- Replaced `.dict()` with `.model_dump()`
- Updated `Config` class to `model_config` with `ConfigDict`
- Fixed all deprecation warnings

#### 2. **Modern LLM Integration** 🤖
- Added comprehensive LLM client module (`src/llm_client.py`)
- Support for OpenAI (gpt-4o-mini, latest SDK v1.54+)
- Support for Anthropic (claude-3-5-sonnet-20241022, latest SDK v0.39+)
- Mock LLM client for testing without API keys
- Unified interface for all LLM providers
- Async/await support throughout

#### 3. **Configuration Management** ⚙️
- Added `pydantic-settings` for modern config management
- Environment variable support via `.env` files
- Structured configuration with validation (`src/config.py`)
- Separate configs for: LLM, Market, Portfolio, Agent, Simulation
- `.env.example` template provided

#### 4. **Updated Dependencies** 📦
- FastAPI: 0.104.0 → 0.115.0
- Uvicorn: 0.24.0 → 0.32.0
- NumPy: 1.24.0 → 2.1.0
- Pandas: 2.1.0 → 2.2.0
- Pydantic: 2.5.0 → 2.11.0
- Pytest: 7.4.0 → 8.3.0
- Black: 23.7.0 → 24.10.0
- Added: pydantic-settings 2.6.0, httpx 0.27.0, ruff 0.7.0
- All dependencies updated to October 2025 versions

#### 5. **Improved Portfolio Management** 💰
- Increased default position size limit from 10% to 20%
- More flexible risk limits configuration
- Better error messages and logging
- Configurable via environment variables

#### 6. **Enhanced Agent System** 🤝
- Agents now support LLM client injection
- Improved `_llm_reasoning` method with actual LLM calls
- Better error handling and fallbacks
- More detailed logging

#### 7. **Code Quality Improvements** 🎯
- Added Ruff linter (modern, fast Python linter)
- Better type hints throughout
- Improved async patterns
- More comprehensive documentation

### Breaking Changes

- **Pydantic Models**: If you were using `.dict()` method, update to `.model_dump()`
- **Agent Initialization**: BaseAgent now accepts optional `llm_client` parameter
- **Configuration**: New config system via `src/config.py` (optional, backwards compatible)

### Migration Guide

#### Using New LLM Integration

```python
from src.llm_client import create_llm_client
from src.agents.trader_agent import TraderAgent

# Create LLM client
llm_client = create_llm_client(
    provider="openai",  # or "anthropic" or "mock"
    api_key="your-api-key",
    model="gpt-4o-mini"
)

# Create agent with LLM
agent = TraderAgent(
    name="SmartTrader",
    llm_client=llm_client
)
```

#### Using Configuration System

```python
from src.config import get_config

config = get_config()

# Access sub-configurations
print(config.llm.provider)
print(config.portfolio.initial_cash)
print(config.agent.coordination_interval)
```

#### Environment Variables

Create a `.env` file (copy from `.env.example`):

```bash
LLM_PROVIDER=openai
LLM_OPENAI_API_KEY=your_key_here
LLM_OPENAI_MODEL=gpt-4o-mini
PORTFOLIO_INITIAL_CASH=1000000.0
```

### Installation

```bash
# Install base dependencies
uv sync

# Install with development tools
uv sync --extra dev

# Install with LLM integration
uv sync --extra llm

# Install everything
uv sync --all-extras
```

### Testing

All tests now pass with the updated dependencies:

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=src

# Run specific test file
uv run pytest tests/test_agents.py -v
```

### New Features to Try

1. **Real LLM Integration**: Set up OpenAI or Anthropic API keys and run agents with actual LLM reasoning
2. **Configuration Management**: Customize behavior via `.env` file
3. **Modern Python Features**: All async/await patterns, type hints, and latest stdlib features

### Future Enhancements (Roadmap)

- [ ] Implement structured output parsing for LLM responses
- [ ] Add LangChain integration for advanced prompting
- [ ] WebSocket support for real-time market data
- [ ] Enhanced visualization dashboard with Plotly
- [ ] Database integration for persistent storage
- [ ] API endpoints for external system integration
- [ ] Docker containerization
- [ ] Kubernetes deployment configs

### Notes

- Mock LLM client is used by default (no API keys needed for testing)
- All original functionality preserved and working
- Portfolio manager tests now pass with updated limits
- Ready for production LLM integration

### Contributors

Updated to modern standards as of October 2, 2025.
