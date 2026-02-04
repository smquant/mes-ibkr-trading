from ib_insync import IB, ContFuture, util


class IBKRBroker:
    def __init__(self, host: str, port: int, client_id: int, timeout: int = 5):
        self.host = host
        self.port = port
        self.client_id = client_id
        self.timeout = timeout
        self.ib = IB()

    def connect(self) -> IB:
        util.startLoop()
        self.ib.connect(
            self.host, self.port, clientId=self.client_id, timeout=self.timeout
        )
        return self.ib

    def disconnect(self) -> None:
        if self.ib.isConnected():
            self.ib.disconnect()

    def continuous_future(self, symbol: str, exchange: str = "CME"):
        cf = ContFuture(symbol=symbol, exchange=exchange)
        self.ib.qualifyContracts(cf)
        return cf
