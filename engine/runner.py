from data.store import bars_to_df


class Runner:
    def __init__(self, ib, bars, strategy, executor, store_path: str):
        self.ib = ib
        self.bars = bars
        self.strategy = strategy
        self.executor = executor
        self.store_path = store_path

    def run(self):
        print("📡 Running event loop. Ctrl+C to stop.")
        last_ts = None

        def on_update(bars, has_new_bar: bool):
            nonlocal last_ts
            df = bars_to_df(bars)
            if df.empty:
                return

            # new bar close event is your “decision point”
            if has_new_bar:
                ts = df.index.max()
                if last_ts == ts:
                    return
                last_ts = ts

                target = self.strategy.on_bar_close(df)
                self.executor.apply_target(bars.contract, target)

                # optional persistence
                df.to_csv(self.store_path)

        self.bars.updateEvent += on_update

        try:
            while True:
                self.ib.sleep(1)
        except KeyboardInterrupt:
            print("\n🛑 Stopped.")
        finally:
            self.ib.cancelHistoricalData(self.bars)
