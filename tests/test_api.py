from fastapi.testclient import TestClient

from app.main import app
from app.store import _portfolio, _stocks

client = TestClient(app)


def setup_function() -> None:
    _portfolio.clear()


def test_root() -> None:
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "Stocks API" in data["message"]


def test_list_stocks() -> None:
    response = client.get("/stocks")
    assert response.status_code == 200
    stocks = response.json()
    assert len(stocks) >= 5
    symbols = {s["symbol"] for s in stocks}
    assert "AAPL" in symbols
    assert "GOOGL" in symbols


def test_get_stock() -> None:
    response = client.get("/stocks/AAPL")
    assert response.status_code == 200
    data = response.json()
    assert data["symbol"] == "AAPL"
    assert data["name"] == "Apple Inc."
    assert data["price"] > 0


def test_get_stock_case_insensitive() -> None:
    response = client.get("/stocks/aapl")
    assert response.status_code == 200
    assert response.json()["symbol"] == "AAPL"


def test_get_stock_not_found() -> None:
    response = client.get("/stocks/INVALID")
    assert response.status_code == 404


def test_create_stock() -> None:
    response = client.post(
        "/stocks",
        json={"symbol": "NVDA", "name": "NVIDIA Corporation", "price": 950.0},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["symbol"] == "NVDA"
    assert data["price"] == 950.0

    if "NVDA" in _stocks:
        del _stocks["NVDA"]


def test_create_stock_duplicate() -> None:
    response = client.post(
        "/stocks",
        json={"symbol": "AAPL", "name": "Apple", "price": 100.0},
    )
    assert response.status_code == 409


def test_buy_stock() -> None:
    response = client.post("/portfolio/buy?symbol=AAPL&shares=10")
    assert response.status_code == 200
    assert "Bought" in response.json()["message"]


def test_buy_and_check_portfolio() -> None:
    client.post("/portfolio/buy?symbol=AAPL&shares=5")
    client.post("/portfolio/buy?symbol=MSFT&shares=3")
    response = client.get("/portfolio")
    assert response.status_code == 200
    data = response.json()
    assert data["total_value"] > 0
    assert len(data["items"]) == 2


def test_sell_stock() -> None:
    client.post("/portfolio/buy?symbol=TSLA&shares=10")
    response = client.post("/portfolio/sell?symbol=TSLA&shares=5")
    assert response.status_code == 200
    assert "Sold" in response.json()["message"]


def test_sell_stock_insufficient() -> None:
    response = client.post("/portfolio/sell?symbol=AAPL&shares=1000")
    assert response.status_code == 400


def test_empty_portfolio() -> None:
    response = client.get("/portfolio")
    assert response.status_code == 200
    data = response.json()
    assert data["items"] == []
    assert data["total_value"] == 0.0
