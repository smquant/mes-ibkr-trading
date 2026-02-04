from ib_insync import IB


def stream_live_1min(
    ib: IB, contract, duration: str, bar_size: str, use_rth: bool, what_to_show: str
):
    # keepUpToDate=True gives you rolling updates + new-bar events
    bars = ib.reqHistoricalData(
        contract,
        endDateTime="",
        durationStr=duration,
        barSizeSetting=bar_size,
        whatToShow=what_to_show,
        useRTH=use_rth,
        formatDate=1,
        keepUpToDate=True,
    )
    return bars
