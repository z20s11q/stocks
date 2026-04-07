from app.models import Stock

_stocks: dict[str, Stock] = {
    "AAPL": Stock(
        symbol="AAPL",
        name="Apple Inc.",
        price=227.50,
        change=3.25,
        change_percent=1.45,
    ),
    "GOOGL": Stock(
        symbol="GOOGL",
        name="Alphabet Inc.",
        price=178.30,
        change=-1.10,
        change_percent=-0.61,
    ),
    "MSFT": Stock(
        symbol="MSFT",
        name="Microsoft Corporation",
        price=425.80,
        change=5.60,
        change_percent=1.33,
    ),
    "AMZN": Stock(
        symbol="AMZN",
        name="Amazon.com Inc.",
        price=198.40,
        change=2.15,
        change_percent=1.10,
    ),
    "TSLA": Stock(
        symbol="TSLA",
        name="Tesla Inc.",
        price=245.60,
        change=-4.30,
        change_percent=-1.72,
    ),
}

_portfolio: dict[str, int] = {}


def get_all_stocks() -> list[Stock]:
    return list(_stocks.values())


def get_stock(symbol: str) -> Stock | None:
    return _stocks.get(symbol.upper())


def add_stock(symbol: str, name: str, price: float) -> Stock:
    stock = Stock(
        symbol=symbol.upper(),
        name=name,
        price=price,
        change=0.0,
        change_percent=0.0,
    )
    _stocks[stock.symbol] = stock
    return stock


def buy_stock(symbol: str, shares: int) -> bool:
    symbol = symbol.upper()
    if symbol not in _stocks or shares <= 0:
        return False
    _portfolio[symbol] = _portfolio.get(symbol, 0) + shares
    return True


def sell_stock(symbol: str, shares: int) -> bool:
    symbol = symbol.upper()
    if symbol not in _portfolio or _portfolio[symbol] < shares or shares <= 0:
        return False
    _portfolio[symbol] -= shares
    if _portfolio[symbol] == 0:
        del _portfolio[symbol]
    return True


def get_portfolio() -> dict[str, int]:
    return dict(_portfolio)


def get_portfolio_value() -> float:
    total = 0.0
    for symbol, shares in _portfolio.items():
        stock = _stocks.get(symbol)
        if stock:
            total += stock.price * shares
    return total
