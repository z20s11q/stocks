from fastapi import FastAPI, HTTPException

from app.models import Portfolio, PortfolioItem, Stock, StockCreate
from app.store import (
    add_stock,
    buy_stock,
    get_all_stocks,
    get_portfolio,
    get_portfolio_value,
    get_stock,
    sell_stock,
)

app = FastAPI(
    title="Stocks API",
    description="A simple stock market data and portfolio management API",
    version="0.1.0",
)


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Welcome to the Stocks API", "docs": "/docs"}


@app.get("/stocks", response_model=list[Stock])
def list_stocks() -> list[Stock]:
    return get_all_stocks()


@app.get("/stocks/{symbol}", response_model=Stock)
def read_stock(symbol: str) -> Stock:
    stock = get_stock(symbol)
    if stock is None:
        raise HTTPException(status_code=404, detail=f"Stock {symbol.upper()} not found")
    return stock


@app.post("/stocks", response_model=Stock, status_code=201)
def create_stock(stock_data: StockCreate) -> Stock:
    existing = get_stock(stock_data.symbol)
    if existing is not None:
        raise HTTPException(
            status_code=409,
            detail=f"Stock {stock_data.symbol.upper()} already exists",
        )
    return add_stock(stock_data.symbol, stock_data.name, stock_data.price)


@app.post("/portfolio/buy")
def portfolio_buy(symbol: str, shares: int) -> dict[str, str]:
    if not buy_stock(symbol, shares):
        raise HTTPException(
            status_code=400,
            detail="Cannot buy: invalid symbol or shares",
        )
    return {"message": f"Bought {shares} shares of {symbol.upper()}"}


@app.post("/portfolio/sell")
def portfolio_sell(symbol: str, shares: int) -> dict[str, str]:
    if not sell_stock(symbol, shares):
        raise HTTPException(
            status_code=400,
            detail="Cannot sell: insufficient shares or invalid symbol",
        )
    return {"message": f"Sold {shares} shares of {symbol.upper()}"}


@app.get("/portfolio", response_model=Portfolio)
def read_portfolio() -> Portfolio:
    holdings = get_portfolio()
    items = [PortfolioItem(symbol=s, shares=n) for s, n in holdings.items()]
    total = get_portfolio_value()
    return Portfolio(items=items, total_value=total)
