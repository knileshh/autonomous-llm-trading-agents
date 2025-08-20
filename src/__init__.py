"""
LLM-Powered Autonomous Trading Agents

A simulation framework for evaluating LLM-powered trading agents in synthetic markets.
"""

__version__ = "0.1.0"
__author__ = "Your Name"

from .agent_manager import AgentManager
from .market_simulator import MarketSimulator
from .data_services import DataServices
from .portfolio_manager import PortfolioManager
from .communication_hub import CommunicationHub

__all__ = [
    "AgentManager",
    "MarketSimulator", 
    "DataServices",
    "PortfolioManager",
    "CommunicationHub",
]
