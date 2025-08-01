from flask import Flask, render_template, request

app = Flask(__name__)

exchange_rates = {   
    "AED": 0.044,
    "USD": 0.012,
    "JPY": 1.78,
    "CNY": 0.083
}

@app.route('/')
def home():
    return render_template("cc.html")

@app.route('/submit', methods=['POST'])
def submit():
    
    amount = float(request.form['val1'])
    currency = request.form['ch']
    
    if currency in exchange_rates:
        converted_amount = amount * exchange_rates[currency]
        return f"{amount} INR = {converted_amount:.2f} {currency}"
    else:
        return "Invalid currency selection"

if __name__ == '__main__':
    app.run(port=5004,debug=True)