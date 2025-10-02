"""
Configuration module for LLM Trading Agents.

Uses pydantic-settings for modern configuration management with
environment variable support and validation.
"""

from typing import Optional, Literal
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class LLMConfig(BaseSettings):
    """LLM API configuration."""
    
    model_config = SettingsConfigDict(
        env_prefix="LLM_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    
    # Provider selection
    provider: Literal["openai", "anthropic", "openrouter", "mock"] = "mock"
    
    # OpenAI settings
    openai_api_key: Optional[str] = None
    openai_model: str = "gpt-4o-mini"  # Latest cost-effective model as of Oct 2025
    openai_temperature: float = 0.7
    openai_max_tokens: int = 2000
    
    # Anthropic settings
    anthropic_api_key: Optional[str] = None
    anthropic_model: str = "claude-3-5-sonnet-20241022"  # Latest model as of Oct 2025
    anthropic_temperature: float = 0.7
    anthropic_max_tokens: int = 2000
    
    # Open Router settings
    openrouter_api_key: Optional[str] = None
    openrouter_model: str = "anthropic/claude-3.5-sonnet"  # Can use any Open Router model
    openrouter_temperature: float = 0.7
    openrouter_max_tokens: int = 2000
    
    # Common settings
    timeout: int = 30
    max_retries: int = 3


class MarketConfig(BaseSettings):
    """Market simulation configuration."""
    
    model_config = SettingsConfigDict(
        env_prefix="MARKET_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    
    # Market simulation parameters
    tick_interval: float = 1.0  # seconds
    volatility_base: float = 0.02
    trend_strength: float = 0.001
    
    # Market data
    trading_hours_start: int = 9  # 9 AM
    trading_hours_end: int = 16   # 4 PM
    timezone: str = "America/New_York"


class PortfolioConfig(BaseSettings):
    """Portfolio management configuration."""
    
    model_config = SettingsConfigDict(
        env_prefix="PORTFOLIO_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    
    # Initial portfolio settings
    initial_cash: float = 1000000.0
    
    # Risk management
    max_position_size_pct: float = 0.2  # 20% max per position
    max_total_exposure_pct: float = 0.95  # 95% max invested
    min_cash_reserve_pct: float = 0.02  # 2% cash reserve
    
    # Trading fees
    default_trading_fee: float = 5.0
    fee_percentage: float = 0.001  # 0.1% per trade


class AgentConfig(BaseSettings):
    """Agent configuration."""
    
    model_config = SettingsConfigDict(
        env_prefix="AGENT_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    
    # Agent coordination
    coordination_interval: int = 30  # seconds
    decision_timeout: int = 60  # seconds
    
    # Agent-specific settings
    trader_risk_tolerance: float = 0.5
    research_update_interval: int = 300  # 5 minutes
    risk_check_interval: int = 60  # 1 minute
    market_monitor_interval: int = 10  # seconds


class SimulationConfig(BaseSettings):
    """Overall simulation configuration."""
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    
    # Simulation parameters
    simulation_duration: int = 3600  # 1 hour in seconds
    num_steps: int = 100
    random_seed: Optional[int] = None
    
    # Logging
    log_level: str = "INFO"
    log_file: Optional[str] = "trading_simulation.log"
    
    # Data persistence
    save_results: bool = True
    results_dir: str = "simulation_results"


class AppConfig(BaseSettings):
    """Main application configuration combining all sub-configs."""
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    
    # Sub-configurations
    llm: LLMConfig = Field(default_factory=LLMConfig)
    market: MarketConfig = Field(default_factory=MarketConfig)
    portfolio: PortfolioConfig = Field(default_factory=PortfolioConfig)
    agent: AgentConfig = Field(default_factory=AgentConfig)
    simulation: SimulationConfig = Field(default_factory=SimulationConfig)
    
    # Application settings
    app_name: str = "LLM Trading Agents"
    version: str = "0.2.0"
    debug: bool = False


# Global configuration instance
_config: Optional[AppConfig] = None


def get_config() -> AppConfig:
    """Get or create global configuration instance."""
    global _config
    if _config is None:
        _config = AppConfig()
    return _config


def reload_config() -> AppConfig:
    """Reload configuration from environment/files."""
    global _config
    _config = AppConfig()
    return _config
