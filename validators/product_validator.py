def validate_product(data):
    errors = []

    if not data.get("name"):
        errors.append("name is required")

    if not data.get("price"):
        errors.append("price is required")

    if not data.get("category"):
        errors.append("category is required")

    return errors