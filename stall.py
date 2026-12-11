"""The Stall class."""


class Stall:
    """A hawker stall with a menu."""
    def __init__(self, stall_id, name, location, status="open"):
        self.stall_id = stall_id
        self.stall_name = name
        self.stall_location = location
        self.stall_status = status
        self.menu = []

    def add_item(self, item):
        self.menu.append(item)

    def display_stall_info(self):
        return f"{self.stall_name} @ {self.stall_location} ({self.stall_status})"

    def update_stall_status(self, status):
        self.stall_status = status

    def view_menu(self):
        return list(self.menu)
