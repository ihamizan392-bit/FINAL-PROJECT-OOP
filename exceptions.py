"""Custom exceptions for Hawker Stall Ready Hub."""


class HawkerHubError(Exception):
    """Base class for all Hawker Hub errors."""


class InvalidPriceError(HawkerHubError):
    """Price is zero or negative."""


class InvalidQuantityError(HawkerHubError):
    """Quantity is below 1."""


class InvalidPaymentError(HawkerHubError):
    """Payment amount, cash or card details are invalid."""


class InvalidContactError(HawkerHubError):
    """Phone number is invalid."""


class ItemNotFoundError(HawkerHubError):
    """Item is not in the order."""
