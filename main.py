"""
Main simulation runner for the LLM-Powered Autonomous Trading Agents project.

This script orchestrates the complete trading agent ecosystem in action:
- Initializes market simulator with synthetic assets
- Creates multiple specialized trading agents
- Runs coordinated trading simulation
- Displays results and performance metrics
"""

import asyncio
import logging
from datetime import datetime
from pathlib import Path
import sys
import json
from typing import Any

# Custom JSON encoder for datetime
class DateTimeEncoder(json.JSONEncoder):
    def default(self, obj: Any) -> Any:
        if isinstance(obj, datetime):
            return obj.isoformat()
        return super().default(obj)

# Add src to Python path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

try:
    from agent_manager import AgentManager
    from market_simulator import MarketSimulator
    from data_services import DataServices
    from portfolio_manager import PortfolioManager
    from communication_hub import CommunicationHub, MessageHandler, MessageType, MessagePriority
    from config import AppConfig
    from llm_client import create_llm_client
except ImportError as e:
    # Fallback for development environment
    from src.agent_manager import AgentManager
    from src.market_simulator import MarketSimulator
    from src.data_services import DataServices
    from src.portfolio_manager import PortfolioManager
    from src.communication_hub import CommunicationHub, MessageHandler, MessageType, MessagePriority
    from src.config import AppConfig
    from src.llm_client import create_llm_client


# Configure logging to use standard library instead of loguru for compatibility
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('trading_simulation.log')
    ]
)
logger = logging.getLogger(__name__)


class SimpleMessageHandler(MessageHandler):
    """Simple message handler for demonstration."""
    
    async def handle_message(self, message):
        """Handle incoming messages."""
        logger.info(f"Agent {self.agent_id} received message: {message.subject}")
        
        # Simple auto-response for coordination requests
        if message.message_type == MessageType.COORDINATION_REQUEST:
            return {
                "status": "acknowledged",
                "agent_id": self.agent_id,
                "timestamp": datetime.now(),
                "response": "Coordination request acknowledged"
            }
        
        return None


class TradingSimulation:
    """Main trading simulation orchestrator."""
    
    def __init__(self):
        """Initialize the trading simulation."""
        # Load configuration
        self.config = AppConfig()
        
        # Initialize LLM client for agents
        self.llm_client = create_llm_client(self.config.llm)
        logger.info(f"Initialized LLM client: {self.config.llm.provider}")
        
        # Initialize core components
        self.agent_manager = AgentManager()
        self.market_simulator = MarketSimulator()
        self.data_services = DataServices()
        self.portfolio_manager = PortfolioManager()
        self.communication_hub = CommunicationHub()
        
        # Simulation parameters
        self.simulation_duration = 300  # 5 minutes
        self.trading_symbols = ["AAPL", "GOOGL", "MSFT", "TSLA", "AMZN"]
        
        logger.info("Trading Simulation initialized")
    
    async def setup_environment(self):
        """Set up the complete trading environment."""
        logger.info("Setting up trading environment...")
        
        # 1. Setup market simulator with default assets
        self.market_simulator.setup_default_market()
        await self.market_simulator.start_simulation()
        
        # 2. Setup data services
        self.data_services.setup_default_feeds(self.trading_symbols)
        await self.data_services.start()
        
        # 3. Setup portfolio manager
        await self.portfolio_manager.start()
        
        # 4. Create ONE shared portfolio for collaborative trading
        # All agents work together on this single portfolio
        # Only TraderAgent executes trades; others provide analysis/recommendations
        self.portfolio_manager.create_portfolio(
            portfolio_id="main_trading_portfolio",
            initial_cash=1000000,  # $1M starting capital
            name="Collaborative Multi-Agent Trading Portfolio"
        )
        logger.info("Created shared trading portfolio with $1,000,000 initial capital")
        
        # 5. Setup communication hub
        await self.communication_hub.start()
        
        # 6. Setup agent manager
        await self.agent_manager.start()
        
        logger.info("Trading environment setup completed")
    
    async def create_agents(self):
        """Create and configure trading agents."""
        logger.info("Creating trading agents...")
        
        # Agent configurations - all work on ONE shared portfolio
        # Roles:
        #   - MarketMonitor: Observes market conditions, provides intelligence
        #   - ResearchAnalyst: Analyzes stocks, provides recommendations
        #   - RiskManager: Evaluates risk, validates proposed trades
        #   - TraderAgent: ONLY agent that executes actual trades
        agent_configs = [
            {
                "type": "market_monitor",
                "name": "MarketMonitor_Alpha",
                "portfolio_id": "main_trading_portfolio",
                "config": {"monitored_symbols": self.trading_symbols}
            },
            {
                "type": "research_analyst", 
                "name": "ResearchAnalyst_Beta",
                "portfolio_id": "main_trading_portfolio",
                "config": {"watchlist": self.trading_symbols}
            },
            {
                "type": "risk_manager",
                "name": "RiskManager_Gamma",
                "portfolio_id": "main_trading_portfolio",
                "config": {"max_portfolio_risk": 0.15}
            },
            {
                "type": "trader",
                "name": "TraderAgent_Delta",
                "portfolio_id": "main_trading_portfolio",
                "config": {"max_position_size": 100000}
            },
        ]
        
        agent_ids = []
        
        # Create agents with LLM client
        for config in agent_configs:
            agent_id = await self.agent_manager.create_agent(
                agent_type=config["type"],
                name=config["name"],
                config=config.get("config", {}),
                portfolio_id=config.get("portfolio_id"),  # Pass portfolio_id to agents
                llm_client=self.llm_client  # Pass LLM client for real reasoning
            )
            agent_ids.append(agent_id)
            logger.info(f"Created {config['name']} with portfolio {config.get('portfolio_id')}")
            
            # Register with communication hub
            handler = SimpleMessageHandler(agent_id)
            self.communication_hub.register_agent(agent_id, handler)
            
            # Subscribe to relevant channels
            if "monitor" in config["type"]:
                self.communication_hub.subscribe_to_channel(agent_id, "market_data")
            elif "research" in config["type"]:
                self.communication_hub.subscribe_to_channel(agent_id, "research")
            elif "risk" in config["type"]:
                self.communication_hub.subscribe_to_channel(agent_id, "risk_alerts")
            elif "trader" in config["type"]:
                self.communication_hub.subscribe_to_channel(agent_id, "trade_signals")
        
        logger.info(f"Created {len(agent_ids)} trading agents")
        return agent_ids
    
    async def run_trading_rounds(self, rounds: int = 3):
        """Run multiple trading rounds with agent coordination."""
        logger.info(f"Starting {rounds} trading rounds...")
        
        for round_num in range(1, rounds + 1):
            logger.info(f"\n=== TRADING ROUND {round_num} ===")
            
            # Advance market simulation time between rounds to create price movements
            if round_num > 1:
                await self.market_simulator.advance_time(minutes=120)  # Advance 2 hours between rounds for more volatility
            
            # Get current market data
            market_data = self.market_simulator.get_market_data()
            comprehensive_data = await self.data_services.get_comprehensive_data(self.trading_symbols)
            
            # Update portfolios with current prices
            await self.portfolio_manager.update_all_portfolios(market_data["prices"])
            
            # Prepare context for agents
            context = {
                "round": round_num,
                "market_data": market_data,
                "comprehensive_data": comprehensive_data,
                "portfolio_data": self.portfolio_manager.get_all_portfolios_summary(market_data["prices"]),
                "timestamp": datetime.now(),
            }
            
            # Run coordinated agent decision cycle
            results = await self.agent_manager.coordinate_agents(context)
            
            # Process trading decisions
            await self._process_trading_decisions(results, market_data["prices"])
            
            # Send market updates via communication hub
            await self._broadcast_market_updates(market_data)
            
            # Display round results
            self._display_round_results(round_num, results, market_data)
            
            # Wait before next round
            await asyncio.sleep(10)
        
        logger.info("Trading rounds completed")
    
    async def _process_trading_decisions(self, agent_results: dict, current_prices: dict):
        """Process trading decisions from agents."""
        for agent_id, result in agent_results.get("agent_results", {}).items():
            if not result.get("success"):
                continue
            
            decision_data = result.get("decision", {}).get("decision_data", {})
            
            # Check if this is a trading decision
            if decision_data.get("action") in ["buy", "sell"]:
                symbol = decision_data.get("asset")
                quantity = decision_data.get("quantity", 0)
                action = decision_data.get("action")
                
                if symbol and quantity > 0 and symbol in current_prices:
                    price = current_prices[symbol]
                    
                    # Execute trade in the shared portfolio
                    portfolio_id = "main_trading_portfolio"  # Shared portfolio for all agents
                    
                    try:
                        trade_result = await self.portfolio_manager.execute_trade(
                            portfolio_id=portfolio_id,
                            symbol=symbol,
                            quantity=quantity,
                            price=price,
                            trade_type=action,
                            fees=5.0
                        )
                        
                        if trade_result["success"]:
                            logger.info(f"✅ TRADE EXECUTED: {action.upper()} {quantity} {symbol} @ ${price:.2f} = ${quantity * price:,.2f}")
                            print(f"  💰 Trade: {action.upper()} {quantity} {symbol} @ ${price:.2f}")
                        else:
                            logger.warning(f"❌ TRADE REJECTED: {trade_result['error']}")
                            print(f"  ⚠️  Trade rejected: {trade_result['error']}")
                            
                    except Exception as e:
                        logger.error(f"Error executing trade: {e}")
    
    async def _broadcast_market_updates(self, market_data: dict):
        """Broadcast market updates to all agents."""
        await self.communication_hub.broadcast_to_channel(
            sender_id="system",
            channel_name="market_data",
            message_type=MessageType.MARKET_ALERT,
            subject="Market Data Update",
            content={
                "prices": market_data["prices"],
                "changes": market_data["price_changes"],
                "timestamp": market_data["timestamp"],
                "market_sentiment": market_data["market_sentiment"],
            },
            priority=MessagePriority.NORMAL
        )
    
    def _display_round_results(self, round_num: int, results: dict, market_data: dict):
        """Display results from a trading round."""
        print(f"\n{'='*60}")
        print(f"ROUND {round_num} RESULTS")
        print(f"{'='*60}")
        
        # Market status
        print(f"\nMarket Status:")
        print(f"  Market Open: {market_data['market_open']}")
        print(f"  Market Sentiment: {market_data['market_sentiment']:.2f}")
        print(f"  Volatility Regime: {market_data['volatility_regime']:.2f}")
        print(f"  Active Events: {market_data['active_events']}")
        
        # Current prices
        print(f"\nCurrent Prices:")
        for symbol, price in market_data["prices"].items():
            change = market_data["price_changes"].get(symbol, 0)
            change_pct = change * 100
            change_str = f"{change_pct:+.1f}%" if change != 0 else "0.0%"
            print(f"  {symbol}: ${price:.2f} ({change_str})")
        
        # Agent decisions
        print(f"\nAgent Decisions:")
        agent_results = results.get("agent_results", {})
        for agent_id, result in agent_results.items():
            if result.get("success"):
                decision = result.get("decision", {})
                reasoning = decision.get("reasoning", "No reasoning provided")
                confidence = decision.get("confidence", 0)
                print(f"  {agent_id}: {reasoning[:80]}... (confidence: {confidence:.1%})")
            else:
                print(f"  {agent_id}: ERROR - {result.get('error', 'Unknown error')}")
        
        # Portfolio summary
        portfolio_summary = self.portfolio_manager.get_all_portfolios_summary(market_data["prices"])
        print(f"\nPortfolio Summary:")
        for portfolio_id, portfolio_data in portfolio_summary["portfolios"].items():
            perf = portfolio_data["performance"]
            print(f"  {portfolio_id}:")
            print(f"    Value: ${perf['current_value']:,.2f}")
            print(f"    P&L: ${perf['total_pnl']:,.2f} ({perf['total_return_pct']:+.1f}%)")
            print(f"    Cash: ${perf['cash_position']:,.2f} ({perf['cash_percentage']:.1f}%)")
    
    async def display_final_results(self):
        """Display final simulation results."""
        print(f"\n{'='*80}")
        print("FINAL SIMULATION RESULTS")
        print(f"{'='*80}")
        
        # Get final market state
        market_data = self.market_simulator.get_market_data()
        
        # Portfolio performance
        portfolio_summary = self.portfolio_manager.get_all_portfolios_summary(market_data["prices"])
        
        print(f"\nFinal Portfolio Performance:")
        total_value = 0
        total_pnl = 0
        
        for portfolio_id, portfolio_data in portfolio_summary["portfolios"].items():
            perf = portfolio_data["performance"]
            total_value += perf["current_value"]
            total_pnl += perf["total_pnl"]
            
            print(f"\n{portfolio_id}:")
            print(f"  Initial Value: ${perf['initial_value']:,.2f}")
            print(f"  Final Value: ${perf['current_value']:,.2f}")
            print(f"  Total Return: {perf['total_return_pct']:+.2f}%")
            print(f"  Total P&L: ${perf['total_pnl']:,.2f}")
            print(f"  Trades Executed: {perf['total_trades']}")
            print(f"  Fees Paid: ${perf['total_fees']:.2f}")
            
            # Position details
            positions = portfolio_data.get("positions", {})
            active_positions = {k: v for k, v in positions.items() if v["quantity"] != 0}
            if active_positions:
                print(f"  Active Positions:")
                for symbol, pos in active_positions.items():
                    print(f"    {symbol}: {pos['quantity']} shares @ ${pos['average_price']:.2f}")
                    print(f"      P&L: ${pos['total_pnl']:,.2f}")
        
        print(f"\nOverall Performance:")
        print(f"  Total Portfolio Value: ${total_value:,.2f}")
        print(f"  Total P&L: ${total_pnl:,.2f}")
        
        # Agent statistics
        agent_list = await self.agent_manager.list_agents()
        print(f"\nAgent Performance:")
        for agent in agent_list:
            print(f"  {agent['name']} ({agent['type']}):")
            print(f"    Decisions Made: {agent['decisions_made']}")
            print(f"    State: {agent['state']}")
        
        # Communication statistics
        hub_status = self.communication_hub.get_hub_status()
        print(f"\nCommunication Statistics:")
        print(f"  Messages Exchanged: {hub_status['total_messages']}")
        print(f"  Active Channels: {hub_status['active_channels']}")
        print(f"  Registered Agents: {hub_status['registered_agents']}")
        
        # Market statistics
        sim_status = self.market_simulator.get_simulation_status()
        print(f"\nMarket Statistics:")
        print(f"  Total Assets: {sim_status['total_assets']}")
        print(f"  Market Events: {sim_status['active_events']}")
        print(f"  Final Sentiment: {sim_status['market_sentiment']:.2f}")
        
        # Export results to JSON file
        self.export_results_to_json(portfolio_summary, agent_list, hub_status, sim_status)
    
    def export_results_to_json(self, portfolio_summary, agent_list, hub_status, sim_status):
        """Export simulation results to a JSON file for analysis."""
        results_data = {
            "portfolio_summary": portfolio_summary,
            "agent_performance": agent_list,
            "communication_statistics": hub_status,
            "market_statistics": sim_status,
        }
        
        # Define file name with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_name = f"simulation_results_{timestamp}.json"
        
        # Write to JSON file
        with open(file_name, "w") as json_file:
            json.dump(results_data, json_file, indent=4, cls=DateTimeEncoder)
        
        logger.info(f"Simulation results exported to {file_name}")
    
    async def save_results_to_file(self, filename: str = "simulation_results.json"):
        """Save detailed simulation results to a JSON file."""
        try:
            # Get final market state
            market_data = self.market_simulator.get_market_data()
            
            # Portfolio performance
            portfolio_summary = self.portfolio_manager.get_all_portfolios_summary(market_data["prices"])
            
            # Agent statistics
            agent_list = await self.agent_manager.list_agents()
            
            # Communication statistics
            hub_status = self.communication_hub.get_hub_status()
            
            # Market statistics
            sim_status = self.market_simulator.get_simulation_status()
            
            # Compile comprehensive results
            results = {
                "simulation_metadata": {
                    "timestamp": datetime.now().isoformat(),
                    "duration_seconds": self.simulation_duration,
                    "trading_symbols": self.trading_symbols,
                    "rounds_completed": 3
                },
                "market_data": {
                    "final_prices": market_data["prices"],
                    "price_changes": market_data["price_changes"],
                    "market_sentiment": market_data["market_sentiment"],
                    "volatility_regime": market_data["volatility_regime"],
                    "total_assets": sim_status["total_assets"],
                    "active_events": sim_status["active_events"]
                },
                "portfolio_performance": portfolio_summary,
                "agent_statistics": {agent["id"]: {
                    "name": agent["name"],
                    "type": agent["type"],
                    "decisions_made": agent["decisions_made"],
                    "state": agent["state"]
                } for agent in agent_list},
                "communication_statistics": hub_status,
                "summary": {
                    "total_portfolio_value": sum(p["performance"]["current_value"] 
                                                for p in portfolio_summary["portfolios"].values()),
                    "total_pnl": sum(p["performance"]["total_pnl"] 
                                   for p in portfolio_summary["portfolios"].values()),
                    "total_trades": sum(p["performance"]["total_trades"] 
                                      for p in portfolio_summary["portfolios"].values()),
                    "simulation_success": True
                }
            }
            
            # Save to file
            output_path = Path(filename)
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(results, f, indent=2, default=str)
            
            logger.info(f"Results saved to {output_path.absolute()}")
            print(f"📊 Detailed results saved to: {output_path.absolute()}")
            
            return results
            
        except Exception as e:
            logger.error(f"Error saving results: {e}")
            print(f"❌ Error saving results: {e}")
            return None

    async def cleanup(self):
        """Clean up simulation resources."""
        logger.info("Cleaning up simulation resources...")
        
        await self.agent_manager.stop()
        await self.market_simulator.stop_simulation()
        await self.data_services.stop()
        await self.portfolio_manager.stop()
        await self.communication_hub.stop()
        
        logger.info("Cleanup completed")


async def main():
    """Main simulation entry point."""
    print("🤖 LLM-Powered Autonomous Trading Agents Simulation")
    print("=" * 60)
    print("Initializing synthetic market environment...")
    
    simulation = TradingSimulation()
    
    try:
        # Setup environment
        await simulation.setup_environment()
        
        # Create agents
        agent_ids = await simulation.create_agents()
        
        print(f"\n✅ Environment ready with {len(agent_ids)} agents")
        print("🎯 Starting trading simulation...")
        
        # Run trading simulation (3 rounds to see price movements and P&L)
        await simulation.run_trading_rounds(rounds=3)
        
        # Display final results
        await simulation.display_final_results()
        
        # Save detailed results to file
        await simulation.save_results_to_file()
        
        print("\n✅ Simulation completed successfully!")
        
    except KeyboardInterrupt:
        print("\n⚠️ Simulation interrupted by user")
    except Exception as e:
        print(f"\n❌ Simulation failed: {e}")
        logger.error(f"Simulation error: {e}")
    finally:
        # Cleanup
        await simulation.cleanup()
        print("👋 Goodbye!")


if __name__ == "__main__":
    # Run the simulation
    asyncio.run(main())
