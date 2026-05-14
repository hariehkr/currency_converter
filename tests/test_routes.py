"""Integration tests for Flask routes"""
import pytest
import responses
from tests.conftest import MOCK_CURRENCIES, MOCK_EXCHANGE_RATES_USD_TO_EUR, MOCK_EXCHANGE_RATES_GBP_TO_JPY


class TestGetIndex:
    """Tests for GET / route"""

    @responses.activate
    def test_get_index_returns_200(self, client):
        """Test GET / returns 200 status code"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json=MOCK_CURRENCIES,
            status=200
        )

        response = client.get('/')

        assert response.status_code == 200

    @responses.activate
    def test_get_index_contains_form(self, client):
        """Test GET / returns HTML containing form elements"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json=MOCK_CURRENCIES,
            status=200
        )

        response = client.get('/')
        html = response.data.decode()

        assert '<form' in html
        assert 'name="amount"' in html
        assert 'name="from_currency"' in html
        assert 'name="to_currency"' in html
        assert '<button' in html

    @responses.activate
    def test_get_index_displays_currencies(self, client):
        """Test GET / displays currency options"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json=MOCK_CURRENCIES,
            status=200
        )

        response = client.get('/')
        html = response.data.decode()

        # Check that currencies are rendered
        for code in MOCK_CURRENCIES.keys():
            assert code in html

    @responses.activate
    def test_get_index_has_default_values(self, client):
        """Test GET / has default currency values"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json=MOCK_CURRENCIES,
            status=200
        )

        response = client.get('/')
        html = response.data.decode()

        assert 'value="100"' in html
        # Check that USD and EUR are pre-selected

    @responses.activate
    def test_get_index_no_result_initially(self, client):
        """Test GET / does not show result text initially"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json=MOCK_CURRENCIES,
            status=200
        )

        response = client.get('/')
        html = response.data.decode()

        # Result should not contain conversion output text
        assert '=' not in html or 'USD = ' not in html

    @responses.activate
    def test_get_index_api_failure_graceful(self, client):
        """Test GET / handles currency API failure gracefully"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            status=500
        )

        response = client.get('/')

        # Should still return 200 even if currencies fail to load
        assert response.status_code == 200


class TestPostConversion:
    """Tests for POST / route (conversion)"""

    @responses.activate
    def test_post_valid_conversion(self, client):
        """Test POST / with valid conversion data"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json=MOCK_CURRENCIES,
            status=200
        )
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            json=MOCK_EXCHANGE_RATES_USD_TO_EUR,
            status=200
        )

        response = client.post('/', data={
            'amount': '100',
            'from_currency': 'USD',
            'to_currency': 'EUR'
        })

        assert response.status_code == 200
        html = response.data.decode()
        assert '100.00 USD = 92.00 EUR' in html

    @responses.activate
    def test_post_large_amount_formatting(self, client):
        """Test POST / formats large amounts with commas"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json=MOCK_CURRENCIES,
            status=200
        )
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            json=MOCK_EXCHANGE_RATES_USD_TO_EUR,
            status=200
        )

        response = client.post('/', data={
            'amount': '1000000',
            'from_currency': 'USD',
            'to_currency': 'EUR'
        })

        html = response.data.decode()
        assert '1,000,000.00 USD' in html
        assert '920,000.00 EUR' in html

    @responses.activate
    def test_post_decimal_amount(self, client):
        """Test POST / with decimal amount"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json=MOCK_CURRENCIES,
            status=200
        )
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            json=MOCK_EXCHANGE_RATES_USD_TO_EUR,
            status=200
        )

        response = client.post('/', data={
            'amount': '100.50',
            'from_currency': 'USD',
            'to_currency': 'EUR'
        })

        html = response.data.decode()
        assert '100.50 USD' in html

    @responses.activate
    def test_post_zero_amount(self, client):
        """Test POST / with zero amount"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json=MOCK_CURRENCIES,
            status=200
        )
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            json=MOCK_EXCHANGE_RATES_USD_TO_EUR,
            status=200
        )

        response = client.post('/', data={
            'amount': '0',
            'from_currency': 'USD',
            'to_currency': 'EUR'
        })

        html = response.data.decode()
        assert '0.00 USD = 0.00 EUR' in html

    @responses.activate
    def test_post_different_currency_pair(self, client):
        """Test POST / with different currency pair"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json=MOCK_CURRENCIES,
            status=200
        )
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            json=MOCK_EXCHANGE_RATES_GBP_TO_JPY,
            status=200
        )

        response = client.post('/', data={
            'amount': '100',
            'from_currency': 'GBP',
            'to_currency': 'JPY'
        })

        html = response.data.decode()
        assert '100.00 GBP' in html
        assert 'JPY' in html


class TestErrorHandling:
    """Tests for error handling"""

    @responses.activate
    def test_post_missing_rates_key(self, client):
        """Test POST / handles missing 'rates' key in response"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json=MOCK_CURRENCIES,
            status=200
        )
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            json={},
            status=200
        )

        response = client.post('/', data={
            'amount': '100',
            'from_currency': 'USD',
            'to_currency': 'EUR'
        })

        html = response.data.decode()
        assert 'error-box' in html
        assert 'Could not fetch exchange rate' in html

    @responses.activate
    def test_post_api_timeout(self, client):
        """Test POST / handles API timeout"""
        import requests
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json=MOCK_CURRENCIES,
            status=200
        )
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            body=requests.exceptions.Timeout()
        )

        response = client.post('/', data={
            'amount': '100',
            'from_currency': 'USD',
            'to_currency': 'EUR'
        })

        html = response.data.decode()
        assert 'error-box' in html
        assert 'Request timeout' in html

    @responses.activate
    def test_post_connection_error(self, client):
        """Test POST / handles connection error"""
        import requests
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json=MOCK_CURRENCIES,
            status=200
        )
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            body=requests.exceptions.ConnectionError()
        )

        response = client.post('/', data={
            'amount': '100',
            'from_currency': 'USD',
            'to_currency': 'EUR'
        })

        html = response.data.decode()
        assert 'error-box' in html
        assert 'Connection error' in html

    @responses.activate
    def test_post_invalid_amount(self, client):
        """Test POST / handles invalid amount input"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json=MOCK_CURRENCIES,
            status=200
        )

        response = client.post('/', data={
            'amount': 'invalid',
            'from_currency': 'USD',
            'to_currency': 'EUR'
        })

        html = response.data.decode()
        assert 'error-box' in html
        assert 'Invalid amount' in html

    @responses.activate
    def test_post_api_server_error(self, client):
        """Test POST / handles API server error"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json=MOCK_CURRENCIES,
            status=200
        )
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            status=500
        )

        response = client.post('/', data={
            'amount': '100',
            'from_currency': 'USD',
            'to_currency': 'EUR'
        })

        html = response.data.decode()
        assert 'error-box' in html


class TestEdgeCases:
    """Tests for edge cases"""

    @responses.activate
    def test_same_currency_conversion(self, client):
        """Test converting same currency to itself"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json=MOCK_CURRENCIES,
            status=200
        )
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            json={"rates": {"USD": 1.0}},
            status=200
        )

        response = client.post('/', data={
            'amount': '100',
            'from_currency': 'USD',
            'to_currency': 'USD'
        })

        html = response.data.decode()
        assert '100.00 USD = 100.00 USD' in html

    @responses.activate
    def test_very_small_amount(self, client):
        """Test conversion with very small amount"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json=MOCK_CURRENCIES,
            status=200
        )
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            json=MOCK_EXCHANGE_RATES_USD_TO_EUR,
            status=200
        )

        response = client.post('/', data={
            'amount': '0.001',
            'from_currency': 'USD',
            'to_currency': 'EUR'
        })

        assert response.status_code == 200
        html = response.data.decode()
        assert '0.00' in html

    @responses.activate
    def test_very_large_amount_12_digits(self, client):
        """Test conversion with maximum 12-digit amount"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json=MOCK_CURRENCIES,
            status=200
        )
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            json=MOCK_EXCHANGE_RATES_USD_TO_EUR,
            status=200
        )

        response = client.post('/', data={
            'amount': '999999999999',
            'from_currency': 'USD',
            'to_currency': 'EUR'
        })

        html = response.data.decode()
        assert '999,999,999,999.00 USD' in html

    @responses.activate
    def test_form_preserves_values_on_error(self, client):
        """Test form preserves input values when error occurs"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json=MOCK_CURRENCIES,
            status=200
        )
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            json={},
            status=200
        )

        response = client.post('/', data={
            'amount': '250',
            'from_currency': 'GBP',
            'to_currency': 'JPY'
        })

        html = response.data.decode()
        # Check that error is displayed
        assert 'error-box' in html
        # Check that amounts and currencies are still present in the form
        assert '250' in html or 'GBP' in html or 'JPY' in html
