def calculate_subtotal(unit_price: float, quantity: int) -> float:
    return unit_price * quantity


def calculate_discount(subtotal: float) -> float:
    if subtotal < 100000:
        return 0

    if subtotal < 500000:
        return subtotal * 0.10

    return subtotal * 0.15


def calculate_shipping_cost(
    zone: str,
    total_after_discount: float,
) -> float:
    if total_after_discount >= 700000:
        return 0

    shipping_costs = {
        "local": 8000,
        "regional": 15000,
        "nacional": 25000,
    }

    return shipping_costs[zone]


def calculate_order_total(
    unit_price: float,
    quantity: int,
    zone: str,
) -> float:
    subtotal = calculate_subtotal(unit_price, quantity)
    discount = calculate_discount(subtotal)
    total_after_discount = subtotal - discount

    shipping = calculate_shipping_cost(
        zone,
        total_after_discount,
    )

    return total_after_discount + shipping