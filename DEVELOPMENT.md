# Development Guide

## Quick Start

1. **Install dependencies** (choose one):
   ```bash
   # Using uv (recommended)
   uv sync
   
   # Using pip
   pip install -r requirements.txt
   ```

2. **Run the simulation**:
   ```bash
   # Simple method
   python run.py
   
   # Direct method
   python main.py
   ```

3. **Run tests**:
   ```bash
   # Using uv
   uv run pytest
   
   # Using pip
   pytest
   ```

## Project Structure

```
llm_trading_agents/
├── src/                          # Core source code
│   ├── agents/                   # Agent implementations
│   │   ├── base_agent.py        # Base agent class
│   │   ├── trader_agent.py      # Trading execution agent
│   │   ├── research_analyst.py  # Market research agent
│   │   ├── risk_manager.py      # Risk management agent
│   │   └── market_monitor.py    # Market monitoring agent
│   ├── agent_manager.py         # Agent lifecycle management
│   ├── market_simulator.py      # Synthetic market simulation
│   ├── data_services.py         # Data feeds and management
│   ├── portfolio_manager.py     # Portfolio and P&L tracking
│   └── communication_hub.py     # Inter-agent communication
├── tests/                       # Unit tests
├── main.py                      # Main simulation runner
├── run.py                       # Quick start script
├── pyproject.toml              # Project configuration
└── requirements.txt            # Pip dependencies
```

## Key Features

- **5-Stage Decision Pipeline**: Each agent follows Info Gathering → Analysis → Strategy → Risk → Execution
- **Async Communication**: Agents communicate via message passing and channels
- **Synthetic Market**: Realistic market simulation with events and volatility
- **Portfolio Management**: Full position tracking with P&L calculations
- **Risk Management**: Portfolio-level risk monitoring and constraints
- **Modular Design**: Easy to extend with new agent types and strategies

## Development Tasks

### Immediate TODOs
- [ ] Replace mock LLM calls with actual API integration
- [ ] Add more sophisticated market events
- [ ] Implement advanced risk metrics (VaR, etc.)
- [ ] Add data visualization dashboard
- [ ] Create more complex trading strategies

### LLM Integration
1. Add your API keys to environment variables
2. Uncomment LLM dependencies in pyproject.toml
3. Replace `_llm_reasoning` stubs in agent classes
4. Example LLM integration:
   ```python
   async def _llm_reasoning(self, prompt, context):
       # OpenAI example
       response = await openai_client.chat.completions.create(
           model="gpt-4",
           messages=[{"role": "user", "content": prompt}]
       )
       return response.choices[0].message.content
   ```

### Adding New Agents
1. Create new agent class inheriting from `BaseAgent`
2. Implement the 5 abstract methods
3. Add agent type to `AgentManager.agent_types`
4. Register in communication hub if needed

### Custom Market Events
```python
# Example custom event injection
market_simulator.inject_market_event(
    event_type="fed_announcement",
    severity=0.3,  # -1.0 to 1.0
    duration=120,  # minutes
    affected_symbols=["SPY", "QQQ"],
    description="Fed rate decision"
)
```

## Configuration

Key configuration options in agent classes:
- `max_position_size`: Maximum position size per asset
- `max_portfolio_risk`: Maximum portfolio volatility
- `coordination_interval`: How often agents coordinate
- `simulation_speed`: Market simulation speed multiplier

## Logging

Logs are written to both console and `trading_simulation.log`. Adjust logging level in `main.py`.

## Testing

Tests cover core functionality:
- Agent decision pipeline
- Portfolio management
- Market simulation
- Inter-agent communication

Run specific test modules:
```bash
pytest tests/test_agents.py -v
```
