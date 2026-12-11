"""Sample data: the stall and its menu."""
from menu_item import Food, NoodleDish, Drinks
from stall import Stall


def build_stall():
    """Create the Hawker Ready Hub stall with its starting menu."""
    stall = Stall("S01", "Hawker Ready Hub", "Kuching", "open")
    stall.add_item(NoodleDish("F01", "Kolo Mee", 6.0, "Dry noodles with minced meat"))
    stall.add_item(NoodleDish("F02", "Laksa Sarawak", 8.5, "Spicy broth", noodle_type="vermicelli"))
    stall.add_item(Food("F03", "Nasi Lemak", 5.0, "Coconut rice", "rice"))
    stall.add_item(Drinks("D01", "Teh C Peng", 2.5, "Iced tea"))
    stall.add_item(Food("F04", "Ayam Penyet", 9.5, "Smashed fried chicken", "rice", spice_level="hot"))
    stall.add_item(NoodleDish("F05", "Mee Jawa", 7.0, "Sweet gravy noodles", noodle_type="yellow noodles"))
    stall.add_item(Drinks("D02", "Teh O Ais Limau", 3.0, "Iced lime tea"))
    return stall
