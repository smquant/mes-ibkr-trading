from config.config import AppConfig
from config.logging_config import setup_logger
from broker.ibkr import IBKRBroker
from data.live import stream_live_1min
from data.store import bars_to_df


def main():
    cfg = AppConfig()
    log = setup_logger(name="experiment")

    broker = IBKRBroker(
        cfg.ibkr.host, cfg.ibkr.port, cfg.ibkr.client_id, cfg.ibkr.timeout
    )
    ib = broker.connect()

    try:
        contract = broker.continuous_future(cfg.strategy.symbol, cfg.strategy.exchange)

        bars = stream_live_1min(
            ib,
            contract,
            duration=cfg.data.duration,
            bar_size=cfg.data.bar_size,
            use_rth=False,  # 24h feed
            what_to_show=cfg.data.what_to_show,
        )

        log.info(f"Contract: {contract}")
        log.info("Streaming... will log every new bar close. Ctrl+C to stop.")

        last_ts = None

        def on_update(bars_, has_new_bar: bool):
            nonlocal last_ts
            if not has_new_bar:
                return

            df = bars_to_df(bars_)
            if df.empty:
                return

            ts = df.index.max()
            if last_ts == ts:
                return
            last_ts = ts

            last = df.iloc[-1]
            log.info(
                f"BAR {ts} O:{last.open} H:{last.high} L:{last.low} C:{last.close} V:{last.volume}"
            )

            # Example: quick metric you can track
            if len(df) >= 20:
                ret_1 = df["close"].iloc[-1] / df["close"].iloc[-2] - 1.0
                log.info(f"ret_1m={ret_1:.6f}")

        bars.updateEvent += on_update

        while True:
            ib.sleep(1)

    except KeyboardInterrupt:
        log.warning("Stopped by user.")
    finally:
        try:
            ib.cancelHistoricalData(bars)
        except Exception:
            pass
        broker.disconnect()
        log.info("Disconnected.")


if __name__ == "__main__":
    main()
