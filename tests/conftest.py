import pytest

from app.order_service import OrderService
from app.repositories import InMemoryOrderRepository


@pytest.fixture
def order_repository():
    return InMemoryOrderRepository()


@pytest.fixture
def order_service(order_repository):
    return OrderService(order_repository)
 

@pytest.fixture 
def valid_order_data():
    return {
        "order_code": "ORD-001",
        "customer_name": " Quiroga ",
        "zone": " LOCAL ",
        "unit_price": 10000,
        "quantity": 5,
        "product_code": " abc ",
    }