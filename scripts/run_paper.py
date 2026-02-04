from config.config import AppConfig
from broker.ibkr import IBKRBroker
from data.live import stream_live_1min
from strategies.trend_pullback import TrendPullbackStrategy
from execution.executor import Executor
from engine.runner import Runner

def main():
    cfg = AppConfig()

    broker = IBKRBroker(
        host=cfg.ibkr.host,
        port=cfg.ibkr.port,
        client_id=cfg.ibkr.client_id,
        timeout=cfg.ibkr.timeout
    )

    ib = broker.connect()
    try:
        contract = broker.continuous_future(cfg.strategy.symbol, cfg.strategy.exchange)

        bars = stream_live_1min(
            ib,
            contract,
            duration=cfg.data.duration,
            bar_size=cfg.data.bar_size,
            use_rth=cfg.data.use_rth,          # False = 24h
            what_to_show=cfg.data.what_to_show
        )

        strategy = TrendPullbackStrategy(max_position=cfg.strategy.max_position)
        executor = Executor(ib)

        runner = Runner(
            ib=ib,
            bars=bars,
            strategy=strategy,
            executor=executor,
            store_path="data_cache/mes_1min_live.csv"
        )
        runner.run()

    finally:
        broker.disconnect()

if __name__ == "__main__":
    main()
