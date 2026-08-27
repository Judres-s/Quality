from app.exceptions import (
    InvalidCustomerNameError,
    InvalidProductCodeError,
    InvalidPriceError,
    InvalidQuantityError,
    InvalidShippingZoneError,
)


def validate_customer_name(customer_name: str) -> str:
    customer_name = customer_name.strip()

    if len(customer_name) < 3:
        raise InvalidCustomerNameError(
            "Customer name must have at least 3 characters"
        )

    return customer_name


def validate_product_code(product_code: str) -> str:
    product_code = product_code.strip().upper()

    if len(product_code) < 3:
        raise InvalidProductCodeError(
            "Product code must have at least 3 characters"
        )

    return product_code


def validate_unit_price(unit_price: float) -> float:
    if unit_price <= 0:
        raise InvalidPriceError(
            "Unit price must be greater than 0"
        )

    return unit_price


def validate_quantity(quantity: int) -> int:
    if quantity < 1 or quantity > 20:
        raise InvalidQuantityError( 
            "Quantity must be between 1 and 20"
        )

    return quantity


def validate_shipping_zone(zone: str) -> str:
    zone = zone.strip().lower()

    if zone not in {"local", "regional", "nacional"}:
        raise InvalidShippingZoneError(
            "Invalid shipping zone"
        )

    return zone