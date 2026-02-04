from ib_insync import IB


def fetch_historical(
    ib: IB, contract, duration: str, bar_size: str, use_rth: bool, what_to_show: str
):
    return ib.reqHistoricalData(
        contract,
        endDateTime="",
        durationStr=duration,
        barSizeSetting=bar_size,
        whatToShow=what_to_show,
        useRTH=use_rth,
        formatDate=1,
        keepUpToDate=False,
    )
