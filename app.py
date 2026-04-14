from flask import Flask, render_template, jsonify, request, redirect
from services.product_service import *
from validators.product_validator import *

app = Flask(__name__)

def make_response(success=True, data=None, message=""):
    return jsonify({
        "success": success,
        "data": data,
        "message": message
    })

products = [
    {"id": 1, "name": "Laptop", "price": 1200, "category": "Electronics"},
    {"id": 2, "name": "Smartphone", "price": 800, "category": "Electronics"},
    {"id": 3, "name": "Coffee Maker", "price": 150, "category": "Home Appliances"},
    {"id": 4, "name": "Headphones", "price": 200, "category": "Accessories"},
    {"id": 5, "name": "Phone Case", "price": 20, "category": "Accessories"}
]


@app.route('/')
@app.route('/products')
def home():
    errors = validate_filters(request.args)

    if errors:
        return {"errors": errors}, 400

    filters = {
        "min_price": request.args.get('min_price', type=float),
        "max_price": request.args.get('max_price', type=float),
        "search": request.args.get('search'),
        "limit": request.args.get('limit', type=int)
    }

    filtered = get_all_products(products, filters)

    return render_template('products.html', products_list=filtered)


@app.route('/api/products')
@app.route('/api/products/<string:search_term>')
def api_products(search_term=None):
    args = request.args.to_dict()

    if search_term:
        args['search'] = search_term

    errors = validate_filters(args)
    if errors:
        return make_response(False, None, errors), 400

    filters = {
        "min_price": request.args.get('min_price', type=float),
        "max_price": request.args.get('max_price', type=float),
        "search": args.get('search'),
        "limit": request.args.get('limit', type=int)
    }

    results = get_all_products(products, filters)

    return make_response(True, results, "Products fetched successfully")


@app.route('/api/products/id/<int:product_id>')
def get_product(product_id):
    product = get_product_by_id(products, product_id)

    if product:
        return make_response(True, product, "Product found")

    return make_response(False, None, "Product not found"), 404


@app.route('/api/products/<int:product_id>', methods=['PUT'])
def update_product_put(product_id):
    data = request.json

    product = get_product_by_id(products, product_id)

    if not product:
        return make_response(False, None, "Product not found"), 404

    errors = validate_product(data)
    if errors:
        return make_response(False, None, errors), 400

    product['name'] = data.get('name')
    product['price'] = data.get('price')

    return make_response(True, product, "Product updated (PUT)")


@app.route('/api/products/<int:product_id>', methods=['PATCH'])
def update_product_patch(product_id):
    data = request.json

    product = get_product_by_id(products, product_id)

    if not product:
        return make_response(False, None, "Product not found"), 404

    if 'name' in data:
        product['name'] = data['name']

    if 'price' in data:
        product['price'] = data['price']

    return make_response(True, product, "Product updated (PATCH)")


@app.route('/add-product', methods=['GET', 'POST'])
def add_product_view():
    if request.method == 'POST':
        data = request.form.to_dict()

        errors = validate_product(data)
        if errors:
            return {"errors": errors}, 400

        add_product(data, products)

        return redirect('/')

    return render_template('add_product.html')


if __name__ == '__main__':
    app.run(debug=True)