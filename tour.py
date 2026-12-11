"""The OOP Tour: shows R1 to R10 one after another, tag first."""
from datetime import date

from exceptions import InvalidPriceError, InvalidQuantityError
from menu_item import MenuItem
from order import CustomerOrder
from payment import CashPayment, CardPayment, QRPayment


def oop_tour(stall):
    """Prints R1-R10 one after another."""
    print("=== OOP TOUR ===")
    print("[R1] Classes working together: Stall, MenuItem, Food, NoodleDish, Drinks, "
          "Customer, CustomerOrder, OrderItem, Payment x3, Delivery x3")
    print(f"[R2] Class attribute MenuItem.total_items = {MenuItem.total_items}")
    print("[R3] Private attribute with property: setting price = -5")
    try:
        stall.view_menu()[0].price = -5
    except InvalidPriceError as e:
        print("   caught:", e)
    print("[R4] Abstract class: trying MenuItem()")
    try:
        MenuItem("X", "X", 1)
    except TypeError as e:
        print("   caught:", e)
    print("[R5] Inheritance: MenuItem -> Food -> NoodleDish (super() used)")
    print("[R6] Polymorphism: prepare() on different objects")
    for item in stall.view_menu():
        print("  ", item.prepare())
    print("[R6] Polymorphism: make_payment() on 3 payment types")
    for p in (CashPayment("T1", 10, 20), CardPayment("T2", 10, "1" * 16),
              QRPayment("T3", 10, "QR123")):
        print("  ", p.make_payment())
    print(f"[R7] classmethod get_total_items() = {MenuItem.get_total_items()}; "
          f"staticmethod validate_price(4) = {MenuItem.validate_price(4)}")
    print("[R8] Custom exceptions: quantity 0")
    try:
        CustomerOrder("T", date.today()).add_item(stall.view_menu()[0], 0)
    except InvalidQuantityError as e:
        print("   InvalidQuantityError caught:", e)
    print("[R9] UI is separate from the classes (next cell)")
    print("[R10] Every class has a docstring")
    # TODO: add your group's DNA rules A and B here once you know them
