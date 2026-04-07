def validate_product(data):
    errors = []

    name = data.get('name')
    price = data.get('price')

    if not name or len(name.strip()) < 2:
        errors.append("Name must be at least 2 characters")

    try:
        price = float(price)
        if price < 0:
            errors.append("Price must be >= 0")
    except:
        errors.append("Price must be a number")

    return errors


def validate_filters(args):
    errors = []

    min_price = args.get('min_price')
    max_price = args.get('max_price')

    try:
        if min_price is not None:
            min_price = float(min_price)
    except:
        errors.append("min_price must be a number")

    try:
        if max_price is not None:
            max_price = float(max_price)
    except:
        errors.append("max_price must be a number")

    if min_price is not None and max_price is not None:
        if float(min_price) > float(max_price):
            errors.append("min_price must be <= max_price")

    return errors