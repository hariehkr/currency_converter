# Currency Converter App

A sleek, lightweight web application built with Python (Flask) and modern CSS to convert currency amounts using mock exchange rates.

## 🚀 Features
- **Clean UI**: A centered, responsive card layout.
- **Real-time Interaction**: Swap currencies instantly with the toggle button.
- **Flag Support**: Visual flags for every currency in the dropdown.
- **Mock Rates**: Pre-configured rates for USD, EUR, GBP, INR, NPR, JPY, and AUD.

---

## 🛠️ Project Structure
```text
currency_converter/
├── app.py              # Flask backend & conversion logic
└── templates/
    └── index.html      # Frontend (HTML, CSS, & JS)
```

---

## 📋 Step-by-Step Build Process

### 1. Project Initialization
Created a dedicated directory to keep the project organized.
```bash
mkdir currency_converter
cd currency_converter
```

### 2. Backend Development (`app.py`)
- Initialized a **Flask** application.
- Defined a `CURRENCY_DATA` list with codes and flag emojis.
- Created `EXCHANGE_RATES` dictionary to mock conversion values.
- Implemented the conversion formula: `(Amount / FromRate) * ToRate`.

### 3. Frontend Design (`templates/index.html`)
- **CSS**: Used Flexbox to center the card and variables for a professional blue theme.
- **HTML**: Built a form with `number` input for amount and `select` dropdowns for currencies.
- **Jinja2**: Used template loops to dynamically populate the currency selects.

### 4. Interactive Logic (JavaScript)
- Added a `swapCurrencies()` function to switch values between the "From" and "To" dropdowns without refreshing the page.

---

## 🏃 How to Run

1. **Install Dependencies**:
   ```bash
   pip install flask
   ```

2. **Start the Server**:
   ```bash
   python app.py
   ```

3. **Open the App**:
   Navigate to [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

---

## 🧪 Example Conversion
- **Input**: 100 USD
- **Target**: NPR
- **Result**: `100.00 USD = 13,350.00 NPR`
