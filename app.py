from flask import Flask, render_template, jsonify, request, redirect
from models.product import db
from services.product_service import *
from validators.product_validator import *

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///products.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()


def make_response(success=True, data=None, message=""):
    return jsonify({
        "success": success,
        "data": data,
        "message": message
    })



@app.route('/')
@app.route('/products')
def home():
    filters = {
        "min_price": request.args.get('min_price', type=float),
        "max_price": request.args.get('max_price', type=float),
        "search": request.args.get('search'),
        "limit": request.args.get('limit', type=int)
    }

    products = get_all_products(filters)
    return render_template('products.html', products_list=products)



@app.route('/api/products')
def api_products():
    filters = {
        "min_price": request.args.get('min_price', type=float),
        "max_price": request.args.get('max_price', type=float),
        "search": request.args.get('search'),
        "limit": request.args.get('limit', type=int)
    }

    return make_response(True, get_all_products(filters), "success")



@app.route('/api/products/<int:product_id>')
def get_one(product_id):
    product = get_product_by_id(product_id)

    if not product:
        return make_response(False, None, "not found"), 404

    return make_response(True, product, "success")



@app.route('/api/products', methods=['POST'])
def create():
    data = request.json

    errors = validate_product(data)
    if errors:
        return make_response(False, None, errors), 400

    return make_response(True, add_product(data), "created")



@app.route('/api/products/<int:product_id>', methods=['PUT'])
def put(product_id):
    data = request.json

    product = update_product(product_id, data)

    if not product:
        return make_response(False, None, "not found"), 404

    return make_response(True, product, "updated")


@app.route('/api/products/<int:product_id>', methods=['PATCH'])
def patch(product_id):
    data = request.json

    product = update_product(product_id, data)

    if not product:
        return make_response(False, None, "not found"), 404

    return make_response(True, product, "updated")



@app.route('/api/products/<int:product_id>', methods=['DELETE'])
def delete(product_id):
    success = delete_product(product_id)

    if not success:
        return make_response(False, None, "not found"), 404

    return make_response(True, None, "deleted")



@app.route('/add-product', methods=['GET', 'POST'])
def add_product_view():
    if request.method == 'POST':
        data = request.form.to_dict()

        errors = validate_product(data)
        if errors:
            return {"errors": errors}, 400

        add_product(data)
        return redirect('/')

    return render_template('add_product.html')


if __name__ == '__main__':
    app.run(debug=True)