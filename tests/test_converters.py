"""Unit tests for currency converter helper functions"""
import pytest
import responses
from src.converters import get_flag_emoji, get_currencies_with_flags, convert_currency
from tests.conftest import MOCK_CURRENCIES, MOCK_EXCHANGE_RATES_USD_TO_EUR


class TestGetFlagEmoji:
    """Tests for get_flag_emoji function"""

    def test_valid_us_code(self):
        """Test valid US country code returns correct emoji"""
        assert get_flag_emoji("US") == "🇺🇸"

    def test_valid_gb_code(self):
        """Test valid GB country code returns correct emoji"""
        assert get_flag_emoji("GB") == "🇬🇧"

    def test_valid_jp_code(self):
        """Test valid JP country code returns correct emoji"""
        assert get_flag_emoji("JP") == "🇯🇵"

    def test_valid_in_code(self):
        """Test valid IN country code returns correct emoji"""
        assert get_flag_emoji("IN") == "🇮🇳"

    def test_lowercase_input(self):
        """Test lowercase country codes are converted to uppercase"""
        assert get_flag_emoji("us") == "🇺🇸"
        assert get_flag_emoji("gb") == "🇬🇧"

    def test_single_character(self):
        """Test single character input returns None"""
        assert get_flag_emoji("U") is None

    def test_three_characters(self):
        """Test three character input returns None"""
        assert get_flag_emoji("USA") is None

    def test_empty_string(self):
        """Test empty string returns None"""
        assert get_flag_emoji("") is None

    def test_none_input(self):
        """Test None input returns None"""
        assert get_flag_emoji(None) is None

    def test_invalid_country_code(self):
        """Test invalid country code returns None"""
        assert get_flag_emoji("XX") is None
        assert get_flag_emoji("ZZ") is None

    def test_special_characters(self):
        """Test special characters return None"""
        assert get_flag_emoji("@#") is None
        assert get_flag_emoji("1@") is None


class TestGetCurrenciesWithFlags:
    """Tests for get_currencies_with_flags function"""

    @responses.activate
    def test_successful_api_call(self, mock_currencies_response):
        """Test successful API call returns sorted list of currencies"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json=mock_currencies_response,
            status=200
        )

        result = get_currencies_with_flags()

        assert len(result) == len(mock_currencies_response)
        assert all('code' in c and 'name' in c and 'flag' in c for c in result)
        # Check sorting
        codes = [c['code'] for c in result]
        assert codes == sorted(codes)

    @responses.activate
    def test_currency_with_valid_country_code(self):
        """Test currencies with valid country codes get flag emojis"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json={"USD": "US Dollar", "EUR": "Euro"},
            status=200
        )

        result = get_currencies_with_flags()

        usd = next((c for c in result if c['code'] == 'USD'), None)
        assert usd is not None
        assert usd['flag'] == "🇺🇸"

    @responses.activate
    def test_currency_without_country_code(self):
        """Test currencies without country codes get empty string for flag"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            json={"XAU": "Gold", "EUR": "Euro"},
            status=200
        )

        result = get_currencies_with_flags()

        xau = next((c for c in result if c['code'] == 'XAU'), None)
        assert xau is not None
        assert xau['flag'] == ""

    @responses.activate
    def test_api_timeout(self):
        """Test API timeout returns empty list"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            body=requests.exceptions.Timeout()
        )

        result = get_currencies_with_flags()

        assert result == []

    @responses.activate
    def test_api_connection_error(self):
        """Test connection error returns empty list"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            body=requests.exceptions.ConnectionError()
        )

        result = get_currencies_with_flags()

        assert result == []

    @responses.activate
    def test_api_returns_invalid_json(self):
        """Test invalid JSON response returns empty list"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            body='Invalid JSON {]',
            status=200
        )

        result = get_currencies_with_flags()

        assert result == []

    @responses.activate
    def test_api_returns_500(self):
        """Test API server error returns empty list"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/currencies',
            status=500
        )

        result = get_currencies_with_flags()

        assert result == []


class TestConvertCurrency:
    """Tests for convert_currency function"""

    @responses.activate
    def test_valid_conversion(self, mock_exchange_rate_usd_eur):
        """Test valid currency conversion returns correct result"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            json=mock_exchange_rate_usd_eur,
            status=200
        )

        converted, error = convert_currency(100, "USD", "EUR")

        assert error is None
        assert converted == pytest.approx(92.0, rel=1e-5)

    @responses.activate
    def test_zero_amount(self, mock_exchange_rate_usd_eur):
        """Test conversion with zero amount"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            json=mock_exchange_rate_usd_eur,
            status=200
        )

        converted, error = convert_currency(0, "USD", "EUR")

        assert error is None
        assert converted == 0.0

    @responses.activate
    def test_decimal_amount(self, mock_exchange_rate_usd_eur):
        """Test conversion with decimal amount"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            json=mock_exchange_rate_usd_eur,
            status=200
        )

        converted, error = convert_currency(100.50, "USD", "EUR")

        assert error is None
        assert converted == pytest.approx(92.46, rel=1e-5)

    @responses.activate
    def test_large_amount(self, mock_exchange_rate_usd_eur):
        """Test conversion with large amount"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            json=mock_exchange_rate_usd_eur,
            status=200
        )

        converted, error = convert_currency(999999999999, "USD", "EUR")

        assert error is None
        assert converted == pytest.approx(999999999999 * 0.92, rel=1e-5)

    @responses.activate
    def test_different_currency_pair(self, mock_exchange_rate_gbp_jpy):
        """Test conversion with different currency pair"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            json=mock_exchange_rate_gbp_jpy,
            status=200
        )

        converted, error = convert_currency(100, "GBP", "JPY")

        assert error is None
        assert converted == pytest.approx(19203.0, rel=1e-5)

    @responses.activate
    def test_same_currency_conversion(self):
        """Test converting same currency to itself (rate = 1.0)"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            json={"rates": {"USD": 1.0}},
            status=200
        )

        converted, error = convert_currency(100, "USD", "USD")

        assert error is None
        assert converted == 100.0

    @responses.activate
    def test_missing_rates_key(self):
        """Test API response without 'rates' key"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            json={},
            status=200
        )

        converted, error = convert_currency(100, "USD", "EUR")

        assert converted is None
        assert "Could not fetch exchange rate" in error

    @responses.activate
    def test_missing_target_currency_in_rates(self):
        """Test target currency not in rates response"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            json={"rates": {"GBP": 0.79}},
            status=200
        )

        converted, error = convert_currency(100, "USD", "EUR")

        assert converted is None
        assert "Could not fetch exchange rate" in error

    @responses.activate
    def test_connection_timeout(self):
        """Test connection timeout error"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            body=requests.exceptions.Timeout()
        )

        converted, error = convert_currency(100, "USD", "EUR")

        assert converted is None
        assert "Request timeout" in error

    @responses.activate
    def test_connection_error(self):
        """Test connection error"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            body=requests.exceptions.ConnectionError()
        )

        converted, error = convert_currency(100, "USD", "EUR")

        assert converted is None
        assert "Connection error" in error

    @responses.activate
    def test_api_server_error(self):
        """Test API server error (500)"""
        responses.add(
            responses.GET,
            'https://api.frankfurter.app/latest',
            status=500
        )

        converted, error = convert_currency(100, "USD", "EUR")

        assert converted is None
        assert "Error:" in error


# Import requests for exception testing
import requests
