import pytest

from app.exceptions import (
    InvalidCustomerNameError,
    InvalidProductCodeError,
    InvalidPriceError,
    InvalidQuantityError,
    InvalidShippingZoneError,
)

from app.validators import (
    validate_customer_name,
    validate_product_code,
    validate_quantity,
    validate_shipping_zone,
    validate_unit_price,
)


# CP-01
def test_customer_name_is_normalized():
    assert validate_customer_name("  Daniela  ") == "Daniela"


# CP-02
def test_customer_name_accepts_three_characters():
    assert validate_customer_name("Ana") == "Ana"


# CP-03
def test_customer_name_rejects_too_short_values():
    with pytest.raises(InvalidCustomerNameError):
        validate_customer_name("An")


# CP-04
def test_product_code_is_normalized():
    assert validate_product_code(" abc ") == "ABC"


# CP-05
def test_product_code_accepts_three_characters():
    assert validate_product_code("ABC") == "ABC"


# CP-06
def test_product_code_rejects_too_short_values():
    with pytest.raises(InvalidProductCodeError):
        validate_product_code("AB")


# CP-07
def test_unit_price_accepts_positive_value():
    assert validate_unit_price(1000) == 1000


# CP-08
def test_unit_price_accepts_small_positive_value():
    assert validate_unit_price(0.01) == 0.01


# CP-09
def test_unit_price_rejects_zero():
    with pytest.raises(InvalidPriceError):
        validate_unit_price(0)


# CP-10 y CP-11
@pytest.mark.parametrize("quantity", [1, 20])
def test_quantity_accepts_boundaries(quantity):
    assert validate_quantity(quantity) == quantity


# CP-12 y CP-13
@pytest.mark.parametrize("quantity", [0, 21])
def test_quantity_rejects_invalid_values(quantity):
    with pytest.raises(InvalidQuantityError):
        validate_quantity(quantity)


# CP-14
def test_shipping_zone_is_normalized():
    assert validate_shipping_zone(" LOCAL ") == "local"

# Parametrización: 2 escenarios
@pytest.mark.parametrize(
    "zone",
    ["local", "regional", "nacional"],
)
def test_shipping_zone_accepts_valid_values(zone):
    assert validate_shipping_zone(zone) == zone

# CP-15
def test_shipping_zone_rejects_unknown_zone():
    with pytest.raises(InvalidShippingZoneError):
        validate_shipping_zone("international")
        
@pytest.mark.parametrize(
    "zone",
    ["LOCAL", "regional"],
)
def test_shipping_zone_accepts_valid_values(zone):
    assert validate_shipping_zone(zone) == zone.lower()