class InMemoryOrderRepository:
    def __init__(self) -> None:
        self.orders = []

    def exists_by_code(self, order_code: str) -> bool:
        return any(
            order["order_code"] == order_code
            for order in self.orders
        )

    def save(self, order: dict) -> dict:
        self.orders.append(order)
        return order

    def list_all(self) -> list[dict]:
        return self.orders.copy()