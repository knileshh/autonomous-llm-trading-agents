# Using Open Router with LLM Trading Agents

## What is Open Router?

**Open Router** provides access to **100+ LLM models** through a single API:
- Claude 3.5 Sonnet (Anthropic)
- GPT-4 Turbo (OpenAI)  
- Llama 3.1 70B (Meta)
- Gemini Pro 1.5 (Google)
- Mixtral 8x7B (Mistral)
- And many more!

**Benefits:**
- ✅ One API key for all models
- ✅ Pay-as-you-go pricing
- ✅ No subscriptions needed
- ✅ Easy model switching
- ✅ Competitive pricing

Get your API key at: https://openrouter.ai/keys

---

## Quick Setup (3 Steps)

### 1. Get Your Open Router API Key

```bash
# Go to https://openrouter.ai/keys
# Sign up and create an API key
# It will look like: sk-or-v1-xxxxxxxxxxxxx
```

### 2. Configure Your Environment

Create or edit `.env` file:

```bash
# Use Open Router
LLM_PROVIDER=openrouter
LLM_OPENROUTER_API_KEY=sk-or-v1-your_key_here
LLM_OPENROUTER_MODEL=anthropic/claude-3.5-sonnet
```

### 3. Run the Simulation

```bash
# Install dependencies (if not already)
uv sync

# Run with Open Router
uv run python main.py

# Try the example
uv run python examples/llm_example.py
```

---

## Available Models

### Recommended Models for Trading

**Best Overall:**
```bash
LLM_OPENROUTER_MODEL=anthropic/claude-3.5-sonnet
# Smart, fast, great for analysis
```

**Most Cost-Effective:**
```bash
LLM_OPENROUTER_MODEL=anthropic/claude-3-haiku
# Fast and cheap, good for high-volume trading
```

**Alternative - OpenAI:**
```bash
LLM_OPENROUTER_MODEL=openai/gpt-4-turbo
# Strong reasoning, good for complex strategies
```

**Open Source - Llama:**
```bash
LLM_OPENROUTER_MODEL=meta-llama/llama-3.1-70b-instruct
# Powerful open source option
```

**Google Gemini:**
```bash
LLM_OPENROUTER_MODEL=google/gemini-pro-1.5
# Large context window, good for market analysis
```

### Full Model List

See all available models at: https://openrouter.ai/models

---

## Configuration Options

### Basic Configuration

```bash
# .env file
LLM_PROVIDER=openrouter
LLM_OPENROUTER_API_KEY=sk-or-v1-your_key_here
LLM_OPENROUTER_MODEL=anthropic/claude-3.5-sonnet
LLM_OPENROUTER_TEMPERATURE=0.7
LLM_OPENROUTER_MAX_TOKENS=2000
```

### Advanced Configuration

```python
from src.llm_client import create_llm_client

# Create Open Router client
llm = create_llm_client(
    provider="openrouter",
    api_key="sk-or-v1-your_key_here",
    model="anthropic/claude-3.5-sonnet",
    temperature=0.7,
    max_tokens=2000,
    site_url="https://your-site.com",  # Optional: for Open Router analytics
    app_name="My Trading Bot"          # Optional: for Open Router analytics
)

# Use with agent
from src.agents.trader_agent import TraderAgent

agent = TraderAgent(name="OpenRouter Trader", llm_client=llm)
await agent.start()
```

---

## Pricing

Open Router uses **pay-as-you-go** pricing:

| Model | Input | Output | Speed |
|-------|-------|--------|-------|
| Claude 3 Haiku | $0.25/1M | $1.25/1M | Very Fast |
| Claude 3.5 Sonnet | $3/1M | $15/1M | Fast |
| GPT-4 Turbo | $10/1M | $30/1M | Medium |
| Llama 3.1 70B | $0.59/1M | $0.79/1M | Fast |

**Example costs:**
- 100 trading decisions ≈ $0.05-0.15 (with Claude Haiku)
- 1000 trading decisions ≈ $0.50-1.50 (with Claude Haiku)

Much cheaper than individual API subscriptions!

---

## Testing Without API Key

Want to test first? Use mock mode:

```bash
# .env
LLM_PROVIDER=mock

# Run
uv run python main.py
```

The mock LLM simulates responses without making API calls.

---

## Switching Models

You can easily switch between models:

### Try Different Models

```bash
# Fast and cheap (good for testing)
LLM_OPENROUTER_MODEL=anthropic/claude-3-haiku

# Balanced performance
LLM_OPENROUTER_MODEL=anthropic/claude-3.5-sonnet

# Maximum intelligence
LLM_OPENROUTER_MODEL=openai/gpt-4-turbo

# Open source
LLM_OPENROUTER_MODEL=meta-llama/llama-3.1-70b-instruct
```

### Compare Model Performance

Run experiments with different models:

```python
models = [
    "anthropic/claude-3-haiku",
    "anthropic/claude-3.5-sonnet",
    "openai/gpt-4-turbo",
    "meta-llama/llama-3.1-70b-instruct",
]

for model in models:
    llm = create_llm_client(
        provider="openrouter",
        api_key="your_key",
        model=model
    )
    # Run simulation and compare results
```

---

## Troubleshooting

### API Key Not Working

```bash
# Check if key is set
echo $LLM_OPENROUTER_API_KEY

# Make sure it starts with sk-or-v1-
```

### Rate Limits

Open Router has generous rate limits, but if you hit them:

```bash
# Adjust request rate in config
AGENT_COORDINATION_INTERVAL=60  # Slow down to 60 seconds
```

### Model Not Found

Make sure the model name is correct:
- Use full path: `anthropic/claude-3.5-sonnet`
- Check available models: https://openrouter.ai/models

### Import Errors

```bash
# Install httpx if missing
uv sync

# httpx is required for Open Router
```

---

## Example: Real Trading with Open Router

```python
import asyncio
from src.llm_client import create_llm_client
from src.agents.trader_agent import TraderAgent
from src.config import get_config

async def main():
    # Load config
    config = get_config()
    
    # Create Open Router LLM
    llm = create_llm_client(
        provider="openrouter",
        api_key=config.llm.openrouter_api_key,
        model="anthropic/claude-3.5-sonnet"
    )
    
    # Create smart trader
    trader = TraderAgent(name="OR-Trader", llm_client=llm)
    await trader.start()
    
    # Market context
    context = {
        "market_data": {
            "prices": {"AAPL": 180.50, "TSLA": 250.75},
            "volumes": {"AAPL": 2500000, "TSLA": 4100000}
        },
        "portfolio": {"cash": 1000000.0, "positions": {}}
    }
    
    # Let the LLM decide
    decision = await trader.process_decision_pipeline(context)
    
    print(f"LLM Decision: {decision.decision_data}")
    print(f"Reasoning: {decision.reasoning}")
    print(f"Confidence: {decision.confidence:.1%}")

if __name__ == "__main__":
    asyncio.run(main())
```

---

## Next Steps

1. ✅ Get API key from https://openrouter.ai/keys
2. ✅ Add to `.env` file
3. ✅ Run `uv run python main.py`
4. ✅ Watch your agents trade with real LLM intelligence!
5. ✅ Try different models and compare performance

**Happy Trading with Open Router! 🚀📈**
