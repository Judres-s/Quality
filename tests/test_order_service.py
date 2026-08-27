import pytest

from app.exceptions import DuplicateOrderError


def test_creates_valid_order(
    order_service,
    valid_order_data,
):
    order = order_service.create(valid_order_data)

    assert order["order_code"] == "ORD-001"
 

def test_returns_normalized_data(
    order_service,
    valid_order_data,
):
    order = order_service.create(valid_order_data)

    assert order["customer_name"] == "Quiroga"
    assert order["product_code"] == "ABC"
    assert order["zone"] == "local"


def test_calculates_order_values(
    order_service,
    valid_order_data,
):
    order = order_service.create(valid_order_data)

    assert order["subtotal"] == 50000
    assert order["discount"] == 0
    assert order["shipping"] == 8000
    assert order["total"] == 58000


def test_assigns_pending_status(
    order_service,
    valid_order_data,
):
    order = order_service.create(valid_order_data)

    assert order["status"] == "pending"


def test_saves_exactly_one_valid_order(
    order_service,
    order_repository,
    valid_order_data,
):
    order_service.create(valid_order_data)

    assert len(order_repository.list_all()) == 1


def test_rejects_duplicate_order_code(
    order_service,
    valid_order_data,
):
    order_service.create(valid_order_data)

    with pytest.raises(DuplicateOrderError):
        order_service.create(valid_order_data)


def test_does_not_save_duplicate_order(
    order_service,
    order_repository,
    valid_order_data,
):
    order_service.create(valid_order_data)

    with pytest.raises(DuplicateOrderError):
        order_service.create(valid_order_data)

    assert len(order_repository.list_all()) == 1


def test_allows_two_different_orders(
    order_service,
    order_repository,
    valid_order_data,
):
    order_service.create(valid_order_data)

    second_order = valid_order_data.copy()
    second_order["order_code"] = "ORD-002"

    order_service.create(second_order)

    assert len(order_repository.list_all()) == 2


def test_new_repository_is_empty(order_repository):
    assert order_repository.list_all() == []


def test_invalid_order_is_not_stored(
    order_service,
    order_repository,
    valid_order_data,
):
    invalid_order = valid_order_data.copy()
    invalid_order["quantity"] = 0

    with pytest.raises(Exception):
        order_service.create(invalid_order)

    assert order_repository.list_all() == []