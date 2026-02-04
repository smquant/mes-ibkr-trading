import pandas as pd


class TrendPullbackStrategy:
    def __init__(self, max_position: int = 1):
        self.max_position = max_position

    def on_bar_close(self, df_1min: pd.DataFrame) -> int:
        """
        Return target position: -max_position .. +max_position
        Stub logic: always flat.
        """
        return 0
