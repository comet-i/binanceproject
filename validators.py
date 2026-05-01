def validate_order_params(order_type, price):
    if order_type.upper() == "LIMIT" and (price is None or price <= 0):
        raise ValueError("A valid price is required for LIMIT orders.")
    return True

def validate_quantity(quantity):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")
    return True