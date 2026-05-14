"""Currency conversion helper functions"""
import requests
import pycountry


def get_flag_emoji(country_code):
    """
    Generate flag emoji from a 2-letter country code.
    
    Args:
        country_code: 2-letter ISO 3166-1 alpha-2 country code
        
    Returns:
        Flag emoji string or None if invalid code
    """
    if not country_code or len(country_code) != 2:
        return None
    try:
        # Verify it's a valid country code
        country = pycountry.countries.get(alpha_2=country_code.upper())
        if country is None:
            return None
        # Generate emoji using Regional Indicator Unicode characters
        return ''.join(chr(0x1F1E6 + ord(c) - ord('A')) for c in country_code.upper())
    except:
        return None


def get_currencies_with_flags():
    """
    Fetch all supported currencies from Frankfurter API and generate emojis dynamically.
    
    Returns:
        List of dicts with 'code', 'name', 'flag' keys, sorted by code.
        Returns empty list on API failure.
    """
    try:
        response = requests.get('https://api.frankfurter.app/currencies', timeout=10)
        response.raise_for_status()
        currencies_dict = response.json()
        
        currency_list = []
        for code, name in currencies_dict.items():
            # Extract country code from currency code (first 2 letters)
            country_code = code[:2]
            flag = get_flag_emoji(country_code)
            
            currency_list.append({
                'code': code,
                'name': name,
                'flag': flag if flag else ''
            })
        
        # Sort by currency code for consistency
        return sorted(currency_list, key=lambda x: x['code'])
    except Exception as e:
        print(f"Error fetching currencies from Frankfurter API: {e}")
        return []


def convert_currency(amount, from_curr, to_curr):
    """
    Convert amount from one currency to another using Frankfurter API.
    
    Args:
        amount: Numeric amount to convert
        from_curr: Source currency code
        to_curr: Target currency code
        
    Returns:
        Tuple of (converted_amount, error_message) or (None, error_message) on failure
    """
    try:
        response = requests.get(
            'https://api.frankfurter.app/latest',
            params={'from': from_curr, 'to': to_curr},
            timeout=10
        )
        response.raise_for_status()
        data = response.json()
        
        if 'rates' in data and to_curr in data['rates']:
            rate = data['rates'][to_curr]
            converted = amount * rate
            return converted, None
        else:
            return None, "Could not fetch exchange rate. Please try again."
    except requests.exceptions.Timeout:
        return None, "Request timeout. Please try again."
    except requests.exceptions.ConnectionError:
        return None, "Connection error. Please check your internet connection."
    except Exception as e:
        return None, f"Error: {str(e)}. Please try again."
