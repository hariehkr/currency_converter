# Test Plan: Currency Converter App

## Overview
This document outlines the comprehensive testing strategy for the Currency Converter application using pytest. The plan covers unit tests for helper functions and integration tests for Flask routes, with mocked API calls.

---

## Project Structure After Testing Setup
```
currency_converter/
├── main.py
├── src/
│   ├── __init__.py
│   ├── app.py              # Flask application
│   └── converters.py       # Helper functions (NEW)
├── templates/
│   └── index.html
├── tests/
│   ├── __init__.py         # Package marker (NEW)
│   ├── conftest.py         # Shared fixtures (NEW)
│   ├── test_converters.py  # Unit tests (NEW)
│   └── test_routes.py      # Integration tests (NEW)
├── README.md
└── testplan.md
```

---

## Phase 1: Setup & Dependencies

### Installation
```bash
pip install pytest pytest-mock responses pytest-cov
```

### Files to Create
1. `tests/__init__.py` — Makes tests a Python package
2. `tests/conftest.py` — Pytest configuration and shared fixtures
3. `tests/test_converters.py` — Unit tests for helper functions
4. `tests/test_routes.py` — Integration tests for Flask routes

---

## Phase 2: Refactor App for Testability

### Goal
Extract helper functions from `src/app.py` into a separate `src/converters.py` module to enable pure unit testing without Flask context.

### Changes
1. Create `src/converters.py` with:
   - `get_flag_emoji(country_code)` function
   - `get_currencies_with_flags()` function

2. Update `src/app.py` to import from `converters.py`:
   ```python
   from src.converters import get_flag_emoji, get_currencies_with_flags
   ```

### Benefits
- Decouples business logic from Flask
- Enables testing without HTTP context
- Improves code reusability

---

## Phase 3: Create Test Fixtures (`tests/conftest.py`)

### Fixtures to Create

#### 1. Flask Test App
```python
@pytest.fixture
def app():
    """Create and configure a Flask test application"""
    # Return Flask app with testing=True
```

#### 2. Test Client
```python
@pytest.fixture
def client(app):
    """Return a Flask test client"""
    # Return app.test_client()
```

#### 3. Mock Currencies Response
```python
MOCK_CURRENCIES = {
    "USD": "US Dollar",
    "EUR": "Euro",
    "GBP": "British Pound",
    "INR": "Indian Rupee",
    "NPR": "Nepalese Rupee",
    "JPY": "Japanese Yen",
    "AUD": "Australian Dollar"
}
```

#### 4. Mock Exchange Rate Response
```python
MOCK_EXCHANGE_RATE = {
    "rates": {
        "EUR": 0.92,
        "GBP": 0.79,
        ...
    }
}
```

---

## Phase 4: Unit Tests for Helper Functions (`tests/test_converters.py`)

### Test Suite: `test_get_flag_emoji()`

| Test Case | Input | Expected Output | Description |
|-----------|-------|-----------------|-------------|
| Valid US code | "US" | "🇺🇸" | Converts valid 2-letter country code to flag emoji |
| Valid GB code | "GB" | "🇬🇧" | Converts another valid country code |
| Invalid length (1 char) | "U" | None | Rejects codes shorter than 2 chars |
| Invalid length (3 chars) | "USA" | None | Rejects codes longer than 2 chars |
| Empty string | "" | None | Rejects empty input |
| None input | None | None | Handles None gracefully |
| Invalid country code | "XX" | None | Rejects non-existent country codes |
| Lowercase input | "us" | "🇺🇸" | Handles case insensitivity |

### Test Suite: `test_get_currencies_with_flags()`

| Test Case | Mock Behavior | Expected Result | Description |
|-----------|---------------|-----------------|-------------|
| Successful API call | Returns 7 currencies | List of 7 dicts sorted by code | Parses API response correctly |
| Each currency has required keys | N/A | All have `code`, `name`, `flag` | Data structure validation |
| Currencies with country codes | "USD", "EUR" | Flag emojis present | Emojis generated for valid codes |
| Currencies without country codes | "XAU" (gold) | Empty string instead of emoji | Gracefully handles no emoji |
| API timeout | requests.Timeout | Empty list | Returns empty list on timeout |
| API connection error | requests.ConnectionError | Empty list | Returns empty list on connection error |
| Invalid JSON response | Malformed JSON | Empty list | Handles parse errors |
| Result is sorted | N/A | [AUD, EUR, GBP, INR, JPY, NPR, USD] | Currencies sorted alphabetically |

---

## Phase 5: Integration Tests for Flask Routes (`tests/test_routes.py`)

### Test Suite: `test_get_index()`

| Test Case | Expected Behavior | Assertions |
|-----------|-------------------|-----------|
| GET "/" | Returns homepage | Status 200, HTML contains form |
| Form elements present | All inputs rendered | Input for amount, two selects for currencies |
| Currency options loaded | Currencies from mocked API | Select options match mock data |
| Default values set | Form pre-filled | amount=100, from_curr=USD, to_curr=EUR |
| No conversion yet | No result box | Result div not present in initial load |

### Test Suite: `test_post_conversion()`

| Test Case | Input | Mock API Response | Expected Output | Assertions |
|-----------|-------|-------------------|-----------------|-----------|
| Valid conversion | amount=100, USD→EUR | rate: 0.92 | "100.00 USD = 92.00 EUR" | Status 200, result present |
| Large amount | amount=999999999999, USD→EUR | rate: 0.92 | "999,999,999,999.00 USD = ..." | Proper formatting with commas |
| Decimal amount | amount=100.50, USD→EUR | rate: 0.92 | "100.50 USD = 92.46 EUR" | Handles decimals correctly |
| Zero amount | amount=0, USD→EUR | rate: 0.92 | "0.00 USD = 0.00 EUR" | Edge case works |
| Different currencies | amount=100, GBP→JPY | rate: 192.03 | "100.00 GBP = 19,203.00 JPY" | Works with all currency pairs |

### Test Suite: `test_error_handling()`

| Test Case | Error Scenario | Expected Behavior |
|-----------|----------------|--------------------|
| Missing "rates" key | API returns `{}` | Error message: "Could not fetch exchange rate..." |
| Connection timeout | requests.Timeout | Error message: "Error: ... Please try again." |
| Invalid form data | amount="abc" | ValueError caught, error displayed |
| API returns 400 | Invalid currency pair | Exception caught, user-friendly error shown |
| Network error | requests.ConnectionError | Error message displayed |

### Test Suite: `test_edge_cases()`

| Test Case | Scenario | Expected Result |
|-----------|----------|-----------------|
| Convert same currency | USD → USD | Rate = 1.0, "100.00 USD = 100.00 USD" |
| Very small amount | amount=0.001 | Converts correctly with decimals |
| Very large amount | amount=999999999999 | Handles without overflow |
| Unsupported currency | Try JPX or invalid code | API error or validation error |
| Rapid successive requests | Multiple POST requests | Each request processes independently |

---

## Testing Commands

### Run All Tests
```bash
pytest
```

### Run with Verbose Output
```bash
pytest -v
```

### Run Specific Test File
```bash
pytest tests/test_converters.py
pytest tests/test_routes.py
```

### Run Specific Test Function
```bash
pytest tests/test_converters.py::test_get_flag_emoji_valid_code
pytest tests/test_routes.py::test_post_conversion
```

### Check Code Coverage
```bash
pytest --cov=src
pytest --cov=src --cov-report=html  # Generate HTML report
```

### Run Only Failed Tests (from last run)
```bash
pytest --lf
```

### Run Tests Matching a Pattern
```bash
pytest -k "flag_emoji"
pytest -k "conversion"
```

---

## Test Coverage Goals

| Module | Target Coverage | Priority |
|--------|-----------------|----------|
| `src/converters.py` | 95%+ | Critical |
| `src/app.py` | 90%+ | High |
| Overall | 90%+ | High |

---

## Mocking Strategy

### API Mocking with `responses` Library
```python
import responses

@responses.activate
def test_example():
    responses.add(
        responses.GET,
        'https://api.frankfurter.app/latest',
        json={"rates": {"EUR": 0.92}},
        status=200
    )
    # Test code here
```

### Advantages
- ✅ No actual API calls (tests run offline)
- ✅ Consistent test data
- ✅ Tests don't fail due to network issues
- ✅ Fast test execution
- ✅ Predictable behavior

---

## Continuous Improvement

### Post-Implementation Checks
1. ✅ All tests pass
2. ✅ Coverage is 90%+
3. ✅ No warnings or errors
4. ✅ Tests run in < 5 seconds total

### Next Steps (Optional)
1. Add performance tests (load testing)
2. Add E2E tests with Selenium (if UI testing needed)
3. Set up CI/CD pipeline (GitHub Actions)
4. Add pre-commit hooks to run tests automatically

---

## References
- [Pytest Documentation](https://docs.pytest.org/)
- [Responses Library](https://github.com/getsentry/responses)
- [Flask Testing](https://flask.palletsprojects.com/testing/)
- [pytest-mock](https://pytest-mock.readthedocs.io/)

---

**Document Version**: 1.0  
**Last Updated**: May 14, 2026  
**Status**: Ready for Implementation
