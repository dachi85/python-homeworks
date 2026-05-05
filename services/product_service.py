from models.product import Product, db

def get_all_products(filters):
    query = Product.query

    if filters.get("min_price"):
        query = query.filter(Product.price >= filters["min_price"])

    if filters.get("max_price"):
        query = query.filter(Product.price <= filters["max_price"])

    if filters.get("search"):
        query = query.filter(Product.name.ilike(f"%{filters['search']}%"))

    return [p.to_dict() for p in query.all()]


def get_product_by_id(product_id):
    product = Product.query.get(product_id)
    return product.to_dict() if product else None


def create_product(data):
    product = Product(**data)
    db.session.add(product)
    db.session.commit()
    return product.to_dict()


def update_product(product_id, data):
    product = Product.query.get(product_id)
    if not product:
        return None

    for key, value in data.items():
        setattr(product, key, value)

    db.session.commit()
    return product.to_dict()


def delete_product(product_id):
    product = Product.query.get(product_id)
    if not product:
        return False

    db.session.delete(product)
    db.session.commit()
    return True