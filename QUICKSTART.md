# Quick Start Guide - LLM Trading Agents

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies

```bash
# Install uv package manager (if not installed)
# Windows PowerShell:
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# macOS/Linux:
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install project dependencies
cd llm_trading_agents
uv sync
```

### Step 2: Run with Mock LLM (No API Keys Needed)

```bash
# Run the simulation
uv run python main.py

# Run tests
uv run pytest
```

That's it! The system works with a mock LLM by default.

---

## 🤖 Using Real LLM (Optional)

### Step 3: Set Up API Keys

```bash
# Copy environment template
# Windows PowerShell
Copy-Item .env.example .env
# macOS/Linux
cp .env.example .env

# Edit .env and add your API key(s) (secrets only)
```
```
LLM__OPENROUTER_API_KEY=sk-or-v1-...
# Or
# LLM__OPENAI_API_KEY=sk-...
# LLM__ANTHROPIC_API_KEY=sk-ant-...
```

### Step 4: Install LLM Dependencies

```bash
uv sync --extra llm
```

### Step 5: Choose Provider and Run

```bash
# Set provider and model in config/settings.toml (not in .env):

```
[llm]
provider = "openrouter"  # or openai | anthropic | mock
openrouter_model = "google/gemini-2.5-flash-lite-preview-09-2025"
```

# Run simulation
uv run python main.py

# Optional: try the LLM example
uv run python examples/llm_example.py
```

---

## 📊 Running Tests

```bash
# All tests
uv run pytest

# With coverage
uv run pytest --cov=src --cov-report=html

# Specific test file
uv run pytest tests/test_agents.py -v

# Watch mode (with pytest-watch)
uv run ptw
```

---

## 🎯 Basic Usage

### Creating Agents with LLM

```python
from src.llm_client import create_llm_client
from src.agents.trader_agent import TraderAgent

# Create LLM client
llm = create_llm_client(
    provider="openai",
    api_key="your-api-key",
    model="gpt-4o-mini"
)

# Create agent with LLM
agent = TraderAgent(
    name="SmartTrader",
    llm_client=llm
)

# Start agent
await agent.start()

# Run decision pipeline
context = {
    "market_data": {"prices": {"AAPL": 180.0}},
    "portfolio": {"cash": 100000.0}
}
decision = await agent.process_decision_pipeline(context)

print(f"Decision: {decision.reasoning}")
```

### Using Configuration

```python
from src.config import get_config

# Load config from .env
config = get_config()

# Access settings
print(config.llm.provider)
print(config.portfolio.initial_cash)
print(config.agent.coordination_interval)
```

---

## 🛠️ Development

### Code Quality

```bash
# Format code
uv run black src/ tests/

# Sort imports
uv run isort src/ tests/

# Lint
uv run ruff check src/ tests/

# Type check
uv run mypy src/
```

### Project Structure

```
llm_trading_agents/
├── src/                      # Source code
│   ├── agents/              # Trading agents
│   ├── llm_client.py       # LLM integration
│   ├── config.py           # Configuration
│   ├── agent_manager.py    # Agent management
│   ├── market_simulator.py # Market simulation
│   ├── portfolio_manager.py# Portfolio tracking
│   └── ...
├── tests/                   # Test suite
├── examples/               # Example scripts
├── main.py                 # Main simulation
├── .env.example            # Config template
└── pyproject.toml          # Dependencies
```

---

## 📝 Configuration Options

We split configuration this way:

- `.env` (secrets only): LLM__OPENROUTER_API_KEY, LLM__OPENAI_API_KEY, LLM__ANTHROPIC_API_KEY
- `config/settings.toml` (non-secrets): provider, models, symbols, rounds, etc.
- `config/settings.local.toml` (gitignored): local overrides

Example `config/settings.toml` snippet:

```
[llm]
provider = "openrouter"
openrouter_model = "google/gemini-2.5-flash-lite-preview-09-2025"
openrouter_site_url = "https://example.com"
openrouter_app_name = "LLM Trading Agents"

[simulation]
rounds = 5
trading_symbols = ["AAPL", "GOOGL", "MSFT", "TSLA", "AMZN"]
```

---

## 🎓 For Research

### Running Experiments

```python
# 1. Configure experiment in .env
SIMULATION_DURATION=7200
SIMULATION_RANDOM_SEED=42

# 2. Run multiple trials
for trial in range(10):
    uv run python main.py

# 3. Analyze results
# Results saved in simulation_results_*.json
```

### Collecting Data

The simulation automatically saves:
- Trading decisions
- Portfolio performance
- Market conditions
- Agent coordination logs

Check `simulation_results_*.json` files.

---

## 🆘 Troubleshooting

**Tests failing?**
```bash
# Update dependencies
uv sync --upgrade

# Clear cache
uv cache clean
```

**Import errors?**
```bash
# Reinstall
uv sync --reinstall
```

**LLM not working?**
```bash
# Check API key (PowerShell)
$env:LLM__OPENROUTER_API_KEY

# Install LLM dependencies
uv sync --extra llm

# Test with mock first
uv run python main.py --quiet
```

**Still stuck?**
- Check README.md for detailed docs
- See CHANGELOG.md for recent changes
- Review examples/ directory

---

## 🎉 Next Steps

1. ✅ Run `uv run python main.py`
2. ✅ Run `uv run pytest`
3. ✅ Set up `.env` with your API keys
4. ✅ Try `examples/llm_example.py`
5. ✅ Start building your custom agents!

---

## 📚 Documentation

- **README.md** - Full documentation
- **CHANGELOG.md** - Version history
- **MODERNIZATION_SUMMARY.md** - Recent updates
- **This file** - Quick start guide

---

**Happy Trading! 🚀📈**
