def get_all_products(products, filters: dict):
    results = products

    min_price = filters.get('min_price')
    max_price = filters.get('max_price')
    search = filters.get('search')
    limit = filters.get('limit')

    if search:
        results = [p for p in results if search.lower() in p['name'].lower()]

    if min_price is not None:
        results = [p for p in results if p['price'] >= min_price]

    if max_price is not None:
        results = [p for p in results if p['price'] <= max_price]

    if limit:
        results = results[:limit]

    return results


def get_product_by_id(products, product_id: int):
    for p in products:
        if p['id'] == product_id:
            return p
    return None


def add_product(new_data: dict, existing_data: list):
    new_id = len(existing_data) + 1

    new_product = {
        "id": new_id,
        "name": new_data.get('name'),
        "price": float(new_data.get('price')),
        "category": new_data.get('category')
    }

    existing_data.append(new_product)
    return new_product