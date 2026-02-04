from dataclasses import dataclass

@dataclass(frozen=True)
class IBKRConfig:
    host: str = "127.0.0.1"
    port: int = 7497          # 7497 paper, 7496 live
    client_id: int = 7
    timeout: int = 5

@dataclass(frozen=True)
class DataConfig:
    bar_size: str = "1 min"
    duration: str = "1 D"
    use_rth: bool = False     # ✅ 24h feed for futures
    what_to_show: str = "TRADES"

@dataclass(frozen=True)
class StrategyConfig:
    symbol: str = "MES"       # or ES
    exchange: str = "CME"
    max_position: int = 1

@dataclass(frozen=True)
class RiskConfig:
    daily_max_loss: float = 300.0
    kill_switch: bool = True

@dataclass(frozen=True)
class AppConfig:
    ibkr: IBKRConfig = IBKRConfig()
    data: DataConfig = DataConfig()
    strategy: StrategyConfig = StrategyConfig()
    risk: RiskConfig = RiskConfig()
