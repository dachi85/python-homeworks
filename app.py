from flask import Flask, render_template, jsonify

app = Flask(__name__)

# This is the list of dictionaries as requested
products = [
    {"id": 1, "name": "Monitor", "price": 300, "category": "Office"},
    {"id": 2, "name": "Mouse", "price": 50, "category": "Accessories"},
    {"id": 3, "name": "Keyboard", "price": 80, "category": "Accessories"}
]

@app.route('/')
def home_page():
    # This sends the list to the HTML file
    return render_template('products.html', products_list=products)

@app.route('/api/products')
def api_endpoint():
    # This returns the data as a JSON object
    return jsonify(products)

if __name__ == '__main__':
    app.run(debug=True)