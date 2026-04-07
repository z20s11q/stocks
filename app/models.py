from pydantic import BaseModel


class Stock(BaseModel):
    symbol: str
    name: str
    price: float
    change: float
    change_percent: float


class StockCreate(BaseModel):
    symbol: str
    name: str
    price: float


class PortfolioItem(BaseModel):
    symbol: str
    shares: int


class Portfolio(BaseModel):
    items: list[PortfolioItem]
    total_value: float
