from app.pricing import (
    calculate_discount,
    calculate_shipping_cost,
)


# CP-16
def test_discount_below_100000():
    assert calculate_discount(99999) == 0


# CP-17
def test_discount_at_100000():
    assert calculate_discount(100000) == 10000


# CP-18
def test_discount_at_500000():
    assert calculate_discount(500000) == 75000


# CP-19
def test_discount_above_500000():
    assert calculate_discount(600000) == 90000


# CP-20
def test_local_shipping():
    assert calculate_shipping_cost("local", 50000) == 8000


# CP-21
def test_regional_shipping():
    assert calculate_shipping_cost("regional", 50000) == 15000


# CP-22
def test_national_shipping():
    assert calculate_shipping_cost("nacional", 50000) == 25000
 

# CP-23
def test_free_shipping_at_700000():
    assert calculate_shipping_cost("local", 700000) == 0