from app.exceptions import DuplicateOrderError

from app.pricing import (
    calculate_discount,
    calculate_order_total,
    calculate_shipping_cost, 
    calculate_subtotal,
)

from app.validators import (
    validate_customer_name,
    validate_product_code,
    validate_quantity,
    validate_shipping_zone,
    validate_unit_price,
)


class OrderService:
    def __init__(self, repository) -> None:
        self.repository = repository

    def create(self, data: dict) -> dict:
        customer_name = validate_customer_name(
            data["customer_name"]
        )

        product_code = validate_product_code(
            data["product_code"]
        )

        unit_price = validate_unit_price(
            data["unit_price"]
        )

        quantity = validate_quantity(
            data["quantity"]
        )

        zone = validate_shipping_zone(
            data["zone"]
        )

        if self.repository.exists_by_code(
            data["order_code"]
        ):
            raise DuplicateOrderError(
                "Order code already exists"
            )

        subtotal = calculate_subtotal(
            unit_price,
            quantity,
        )

        discount = calculate_discount(subtotal)

        total_after_discount = subtotal - discount

        shipping = calculate_shipping_cost(
            zone,
            total_after_discount,
        )

        total = calculate_order_total(
            unit_price,
            quantity,
            zone,
        )

        order = {
            "order_code": data["order_code"],
            "customer_name": customer_name,
            "zone": zone,
            "unit_price": unit_price,
            "quantity": quantity,
            "product_code": product_code,
            "subtotal": subtotal,
            "discount": discount,
            "shipping": shipping,
            "total": total,
            "status": "pending",
        }

        return self.repository.save(order)