class OrderError(Exception):
    pass


class InvalidCustomerNameError(OrderError):
    pass


class InvalidProductCodeError(OrderError):
    pass


class InvalidPriceError(OrderError):
    pass


class InvalidQuantityError(OrderError):
    pass


class InvalidShippingZoneError(OrderError):
    pass


class DuplicateOrderError(OrderError):
    pass