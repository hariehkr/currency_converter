"""Pytest configuration and shared fixtures"""
import pytest
import responses
from src.app import create_app


MOCK_CURRENCIES = {
    "USD": "US Dollar",
    "EUR": "Euro",
    "GBP": "British Pound",
    "INR": "Indian Rupee",
    "NPR": "Nepalese Rupee",
    "JPY": "Japanese Yen",
    "AUD": "Australian Dollar"
}

MOCK_EXCHANGE_RATES_USD_TO_EUR = {
    "rates": {
        "EUR": 0.92,
        "GBP": 0.79,
        "INR": 83.30,
        "NPR": 133.50,
        "JPY": 151.80,
        "AUD": 1.52
    }
}

MOCK_EXCHANGE_RATES_GBP_TO_JPY = {
    "rates": {
        "JPY": 192.03
    }
}


@pytest.fixture
def app():
    """Create and configure a Flask test application"""
    app = create_app()
    app.config['TESTING'] = True
    return app


@pytest.fixture
def client(app):
    """Return a Flask test client"""
    return app.test_client()


@pytest.fixture
def mock_currencies_response():
    """Mock response for currencies endpoint"""
    return MOCK_CURRENCIES


@pytest.fixture
def mock_exchange_rate_usd_eur():
    """Mock exchange rate response for USD to EUR"""
    return MOCK_EXCHANGE_RATES_USD_TO_EUR


@pytest.fixture
def mock_exchange_rate_gbp_jpy():
    """Mock exchange rate response for GBP to JPY"""
    return MOCK_EXCHANGE_RATES_GBP_TO_JPY
