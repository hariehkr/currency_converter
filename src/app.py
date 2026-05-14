from flask import Flask, render_template, request
import os
from src.converters import get_currencies_with_flags, convert_currency


def create_app():
    """Application factory function"""
    app = Flask(__name__, template_folder=os.path.join(os.path.dirname(__file__), '..', 'templates'))

    @app.route("/", methods=["GET", "POST"])
    def index():
        currencies = get_currencies_with_flags()
        result = None
        error = None
        amount = 100
        from_curr = "USD"
        to_curr = "EUR"

        if request.method == "POST":
            try:
                amount = float(request.form.get("amount", 100))
                from_curr = request.form.get("from_currency")
                to_curr = request.form.get("to_currency")

                # Get live exchange rate
                converted, error = convert_currency(amount, from_curr, to_curr)
                if converted is not None:
                    result = f"{amount:,.2f} {from_curr} = {converted:,.2f} {to_curr}"
                # error is already set if conversion failed
            except ValueError:
                error = "Invalid amount. Please enter a valid number."
            except Exception as e:
                error = f"Error: {str(e)}. Please try again."

        return render_template("index.html", 
                               currencies=currencies, 
                               result=result,
                               error=error,
                               amount=amount,
                               from_curr=from_curr,
                               to_curr=to_curr)

    return app
