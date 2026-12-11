"""Delivery method classes for Hawker Stall Ready Hub."""

from abc import ABC, abstractmethod
from exceptions import InvalidPriceError


class DeliveryMethod(ABC):
    """Abstract delivery method."""
    def __init__(self, delivery_id, address, fee, status="pending"):
        self.delivery_id = delivery_id
        self.delivery_address = address
        self.delivery_fee = fee
        self.delivery_status = status

    @property
    def delivery_fee(self):
        return self._delivery_fee

    @delivery_fee.setter
    def delivery_fee(self, value):
        if not isinstance(value, (int, float)) or value < 0:
            raise InvalidPriceError("Delivery fee cannot be negative.")
        self._delivery_fee = float(value)

    @abstractmethod
    def calculate_delivery_fee(self):
        ...

    def update_delivery_status(self, status):
        self.delivery_status = status

    def display_delivery_info(self):
        return (f"{type(self).__name__} to {self.delivery_address} "
                f"(fee RM{self.calculate_delivery_fee():.2f}, {self.delivery_status})")


class Pickup(DeliveryMethod):
    """Customer collects at the stall."""
    def __init__(self, delivery_id, location, pickup_time):
        super().__init__(delivery_id, location, 0.0)
        self.pickup_id = f"PU{delivery_id}"
        self.pickup_location = location
        self.pickup_time = pickup_time

    def calculate_delivery_fee(self):
        return 0.0

    def confirm_pickup(self):
        self.update_delivery_status("collected")

    def update_pickup_status(self, status):
        self.update_delivery_status(status)


class HomeDelivery(DeliveryMethod):
    """Rider delivers to the customer."""
    def __init__(self, delivery_id, address, fee, rider_name="unassigned"):
        super().__init__(delivery_id, address, fee)
        self.rider_name = rider_name
        self.estimated_time = "30 min"

    def calculate_delivery_fee(self):
        return self.delivery_fee

    def assign_rider(self, name):
        self.rider_name = name
        self.update_delivery_status("rider assigned")

    def track_delivery(self):
        return f"Rider {self.rider_name}: {self.delivery_status}, ETA {self.estimated_time}"
