"""Menu item classes for Hawker Stall Ready Hub."""

from abc import ABC, abstractmethod
from exceptions import InvalidPriceError


class MenuItem(ABC):
    """Abstract base class for anything a stall sells."""
    total_items = 0

    def __init__(self, item_id, item_name, price, description=""):
        self.item_id = item_id
        self.item_name = item_name
        self.description = description
        self.available = True
        self.price = price
        MenuItem.total_items += 1

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        self._price = MenuItem.validate_price(value)

    @staticmethod
    def validate_price(value):
        if not isinstance(value, (int, float)) or value <= 0:
            raise InvalidPriceError("Price must be positive.")
        return float(value)

    @classmethod
    def get_total_items(cls):
        return cls.total_items

    def check_availability(self):
        return self.available

    def update_price(self, new_price):
        self.price = new_price

    def update_availability(self, status):
        self.available = bool(status)

    @abstractmethod
    def display_item(self):
        ...

    @abstractmethod
    def prepare(self):
        ...

    def __str__(self):
        return f"{self.item_name} (RM{self.price:.2f})"


class Food(MenuItem):
    """A food item sold at a stall."""
    def __init__(self, item_id, item_name, price, description="",
                 food_type="general", portion_size="regular", spice_level="mild"):
        super().__init__(item_id, item_name, price, description)
        self.food_type = food_type
        self.portion_size = portion_size
        self.spice_level = spice_level

    def customize_food(self, portion_size, spice_level):
        self.portion_size = portion_size
        self.spice_level = spice_level

    def display_item(self):
        return f"{self} | {self.food_type}, {self.portion_size}, spice: {self.spice_level}"

    def prepare(self):
        return f"{self.item_name}: cooking..."


class NoodleDish(Food):
    """A noodle dish, e.g. Kolo Mee or Laksa."""
    def __init__(self, item_id, item_name, price, description="",
                 noodle_type="yellow noodles", **kwargs):
        super().__init__(item_id, item_name, price, description,
                         food_type="noodle", **kwargs)
        self.noodle_type = noodle_type

    def prepare(self):
        return f"{super().prepare()} tossing {self.noodle_type}..."


class Drinks(MenuItem):
    """A drink item sold at a stall."""
    def __init__(self, item_id, item_name, price, description="",
                 drink_type="cold", sugar_level="normal", ice_level="normal"):
        super().__init__(item_id, item_name, price, description)
        self.drink_type = drink_type
        self.sugar_level = sugar_level
        self.ice_level = ice_level

    def customize_drink(self, sugar_level, ice_level):
        self.sugar_level = sugar_level
        self.ice_level = ice_level

    def display_item(self):
        return f"{self} | {self.drink_type}, sugar: {self.sugar_level}, ice: {self.ice_level}"

    def prepare(self):
        return f"{self.item_name}: pouring over ice..."
