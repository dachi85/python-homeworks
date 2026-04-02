from flask import Flask, render_template, jsonify, request, redirect, url_for

app = Flask(__name__)

# Our data source
products = [
    {"id": 1, "name": "Laptop", "price": 1200, "category": "Electronics"},
    {"id": 2, "name": "Smartphone", "price": 800, "category": "Electronics"},
    {"id": 3, "name": "Coffee Maker", "price": 150, "category": "Home Appliances"},
    {"id": 4, "name": "Headphones", "price": 200, "category": "Accessories"},
    {"id": 5, "name": "Phone Case", "price": 20, "category": "Accessories"}
]


# 1. Main Page with Filter Form
@app.route('/')
@app.route('/products')
def index():
    # Get query params from the URL (e.g., ?min_price=500)
    min_p = request.args.get('min_price', type=float)
    max_p = request.args.get('max_price', type=float)

    filtered = products
    if min_p is not None:
        filtered = [p for p in filtered if p['price'] >= min_p]
    if max_p is not None:
        filtered = [p for p in filtered if p['price'] <= max_p]

    return render_template('products.html', products_list=filtered)


# 2. Advanced API with Filters and Search
@app.route('/api/products')
@app.route('/api/products/<string:search_term>')
def api_products(search_term=None):
    min_p = request.args.get('min_price', type=float)
    max_p = request.args.get('max_price', type=float)
    limit = request.args.get('limit', type=int)

    results = products

    # Combined Filter: Search + Price
    if search_term:
        results = [p for p in results if search_term.lower() in p['name'].lower()]
    if min_p is not None:
        results = [p for p in results if p['price'] >= min_p]
    if max_p is not None:
        results = [p for p in results if p['price'] <= max_p]

    # Limit filter
    if limit:
        results = results[:limit]

    return jsonify(results)


# 3. Single Product View
@app.route('/api/products/id/<int:product_id>')
def get_single_product(product_id):
    product = next((p for p in products if p['id'] == product_id), None)
    if product:
        return jsonify(product)
    return jsonify({"error": "Product not found"}), 404


# 4. Add Product (GET and POST)
@app.route('/add-product', methods=['GET', 'POST'])
def add_product():
    if request.method == 'POST':
        # Create new product dict from form data
        new_id = len(products) + 1
        new_item = {
            "id": new_id,
            "name": request.form.get('name'),
            "price": float(request.form.get('price')),
            "category": request.form.get('category')
        }
        products.append(new_item)
        return redirect('/')  # Go back to home page

    return render_template('add_product.html')


if __name__ == '__main__':
    app.run(debug=True)