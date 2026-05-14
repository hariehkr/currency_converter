# Currency Converter - Developer Documentation

## 📋 Project Overview

The **Currency Converter** is a modern web application that converts currency amounts between different world currencies in real-time. It uses the **Frankfurter API** to fetch live exchange rates and dynamically generates country flag emojis for each supported currency.

Built with Flask and tested with comprehensive unit and integration tests, this application demonstrates best practices in web development, testing, and code organization.

---

## ✨ Key Features

- **Real-Time Exchange Rates**: Fetches live exchange rates from the Frankfurter API
- **Dynamic Currency Support**: Automatically loads 160+ supported currencies from the API
- **Flag Emojis**: Programmatically generates country flag emojis for each currency (no hardcoding)
- **One-Click Swap**: Instantly swap "From" and "To" currencies with a single button click
- **Prevent Duplicate Selection**: Users cannot select the same currency in both dropdowns
- **Input Validation**: 
  - Maximum 12-digit amount input (999,999,999,999)
  - Decimal number support
  - Proper number formatting with commas
- **Error Handling**: Graceful handling of API failures, timeouts, and network errors
- **Modern UI**: Clean, centered card layout with a professional blue color scheme
- **Responsive Design**: Works seamlessly on desktop and mobile browsers
- **Comprehensive Test Coverage**: 49 unit and integration tests covering all functionality

---

## 🛠️ Technical Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| **Backend Framework** | Flask | 2.x |
| **Language** | Python | 3.8+ |
| **Testing Framework** | pytest | Latest |
| **HTTP Mocking** | responses | For API testing |
| **Country Data** | pycountry | For flag emoji generation |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript | - |
| **API Source** | Frankfurter API | v1 |
| **Package Manager** | pip | - |

---

## 📦 Project Structure

```
currency_converter/
├── main.py                    # Application entry point
├── pytest.ini                 # Pytest configuration
├── documentation.md           # This file
├── README.md                  # Project readme
├── testplan.md               # Test planning document
├── __init__.py               # Root package marker
├── src/
│   ├── __init__.py
│   ├── app.py                # Flask application with routes
│   └── converters.py         # Core currency conversion logic
├── templates/
│   └── index.html            # Web UI template
├── tests/
│   ├── __init__.py
│   ├── conftest.py           # Pytest fixtures and configuration
│   ├── test_converters.py    # Unit tests for helper functions
│   └── test_routes.py        # Integration tests for Flask routes
└── venv/                      # Python virtual environment
```

---

## 🚀 Setup Instructions

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### 1. Installation

#### Clone or Navigate to Project
```bash
cd /home/suji/projects/currency_converter
```

#### Create Virtual Environment
```bash
python3 -m venv venv
```

#### Activate Virtual Environment
```bash
# On Linux/Mac
source venv/bin/activate

# On Windows
venv\Scripts\activate
```

#### Install Dependencies
```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install flask requests pycountry pytest responses pytest-cov
```

### 2. Running the Application

```bash
python main.py
```

The application will start on `http://127.0.0.1:5000`

Open your browser and navigate to the above URL to start using the converter.

### 3. Running Tests

#### Run All Tests
```bash
python -m pytest
```

#### Run with Verbose Output
```bash
python -m pytest -v
```

#### Run Specific Test File
```bash
python -m pytest tests/test_converters.py
python -m pytest tests/test_routes.py
```

#### Run Specific Test
```bash
python -m pytest tests/test_converters.py::TestGetFlagEmoji::test_valid_us_code
```

#### Check Code Coverage
```bash
python -m pytest --cov=src
python -m pytest --cov=src --cov-report=html  # Generate HTML report
```

#### Run Tests Matching a Pattern
```bash
python -m pytest -k "flag_emoji"
python -m pytest -k "conversion"
```

#### Run Only Failed Tests
```bash
python -m pytest --lf
```

### 4. Building (Optional)

For production deployment, create a wheel distribution:

```bash
pip install wheel
python setup.py bdist_wheel
```

---

## 📖 Usage Guide

### Basic Steps to Convert Currency

1. **Open the Application**
   - Navigate to `http://127.0.0.1:5000` in your browser

2. **Enter Amount**
   - Type the amount you want to convert (e.g., 100)
   - Maximum allowed: 999,999,999,999 (12 digits)
   - Supports decimal values (e.g., 100.50)

3. **Select "From" Currency**
   - Click the first dropdown labeled "From"
   - Select the source currency (e.g., USD 🇺🇸)
   - Flag emojis are shown automatically

4. **Select "To" Currency**
   - Click the second dropdown labeled "To"
   - Select the target currency (e.g., EUR 🇪🇺)
   - Note: You cannot select the same currency in both fields

5. **Swap Currencies (Optional)**
   - Click the swap button (⇄) between the dropdowns
   - Instantly swaps the selected currencies

6. **Convert**
   - Click the "Convert Now" button
   - The result will appear below showing the conversion
   - Example: "100.00 USD = 92.00 EUR"

### Error Handling

If an error occurs, the application displays a user-friendly error message:

- **"Could not fetch exchange rate"** — API is not returning the target currency
- **"Request timeout"** — API request took too long
- **"Connection error"** — Network connectivity issue
- **"Invalid amount"** — Amount input is not a valid number

All errors are recoverable — simply correct your input and try again.

---

## 🧪 Testing

### Test Coverage

The project includes 49 comprehensive tests:

#### Unit Tests (24 tests in `test_converters.py`)
- **get_flag_emoji()**: 10 tests for country code validation and emoji generation
- **get_currencies_with_flags()**: 8 tests for API fetching and error handling
- **convert_currency()**: 6 tests for currency conversion logic

#### Integration Tests (25 tests in `test_routes.py`)
- **GET /**: 6 tests for homepage rendering
- **POST /**: 6 tests for currency conversion
- **Error Handling**: 7 tests for various error scenarios
- **Edge Cases**: 6 tests for boundary conditions

### Mocking Strategy

All API calls are mocked using the `responses` library to:
- ✅ Run tests offline (no real network calls)
- ✅ Provide consistent test data
- ✅ Ensure fast test execution (<1 second)
- ✅ Prevent external API failures from breaking tests

### Expected Test Results

```
49 passed in 0.63s
```

Coverage target: **90%+** for all modules

---

## 🔧 Core Modules

### `src/app.py` - Flask Application
- **Purpose**: Main Flask application and request routing
- **Functions**:
  - `create_app()`: Application factory that creates and configures the Flask app
  - `index()`: Handles GET and POST requests for currency conversion

### `src/converters.py` - Currency Conversion Logic
- **Purpose**: Core business logic for currency conversion
- **Functions**:
  - `get_flag_emoji(country_code)`: Generates flag emoji from 2-letter country code
  - `get_currencies_with_flags()`: Fetches all currencies from API with flags
  - `convert_currency(amount, from_curr, to_curr)`: Performs currency conversion

### `templates/index.html` - User Interface
- **Purpose**: Web page template for the currency converter
- **Features**:
  - Responsive form with currency selectors
  - Client-side currency swapping with JavaScript
  - Disabled option handling to prevent duplicate currencies
  - Real-time input validation

### `tests/conftest.py` - Test Configuration
- **Purpose**: Pytest fixtures and mock data
- **Provides**:
  - Flask test app fixture
  - Flask test client fixture
  - Mock API responses for testing

---

## 🌐 API Integration

### Frankfurter API Endpoints Used

#### 1. Get All Currencies
```
GET https://api.frankfurter.app/currencies
```
Returns: JSON object with currency codes and names

Example:
```json
{
  "USD": "US Dollar",
  "EUR": "Euro",
  "GBP": "British Pound",
  ...
}
```

#### 2. Get Exchange Rates
```
GET https://api.frankfurter.app/latest?from=USD&to=EUR
```
Returns: Exchange rates for specified currencies

Example:
```json
{
  "rates": {
    "EUR": 0.92
  }
}
```

### Error Handling
- **Timeouts**: 10-second timeout on all requests
- **Connection Errors**: Gracefully returns empty list or error message
- **Invalid Responses**: Checks for required keys before processing

---

## 📝 Environment Variables (Optional)

Currently, the application uses hardcoded API endpoints. For production, consider:

```bash
export FRANKFURTER_API_URL=https://api.frankfurter.app
export FLASK_DEBUG=False
export FLASK_ENV=production
```

---

## 🐛 Debugging

### Enable Debug Mode
```python
# In main.py
app.run(debug=True)
```

### View Detailed Logs
```bash
python -m pytest -v -s
```

### Check Test Coverage by Module
```bash
python -m pytest --cov=src --cov-report=term-missing
```

---

## 📚 Additional Resources

- **Frankfurter API Documentation**: https://www.frankfurter.app/docs/
- **Flask Documentation**: https://flask.palletsprojects.com/
- **Pytest Documentation**: https://docs.pytest.org/
- **pycountry Documentation**: https://github.com/datasets/countries

---

## 🤝 Contributing

When adding new features:

1. **Write Tests First**: Add tests before implementing features
2. **Follow Naming Conventions**: Use snake_case for functions/variables
3. **Document Changes**: Update this documentation
4. **Run Full Test Suite**: Ensure all 49 tests pass
5. **Check Coverage**: Maintain 90%+ code coverage

---

## 📄 License

This project is open-source and available for educational and commercial use.

---

## ✅ Quick Reference

| Task | Command |
|------|---------|
| Start app | `python main.py` |
| Run tests | `python -m pytest` |
| Run tests (verbose) | `python -m pytest -v` |
| Check coverage | `python -m pytest --cov=src` |
| Activate venv | `source venv/bin/activate` |
| Install deps | `pip install -r requirements.txt` |
| Generate test report | `python -m pytest --cov=src --cov-report=html` |

---

**Last Updated**: May 14, 2026  
**Project Version**: 1.0  
**Maintainer**: Your Name
