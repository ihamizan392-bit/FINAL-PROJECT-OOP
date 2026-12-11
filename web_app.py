"""Flask web server for Hawker Ready Hub: JSON API plus the static website."""
import contextlib
import io
import os
import threading
import webbrowser

from flask import Flask, jsonify, request, send_from_directory
from werkzeug.serving import make_server

from customer import Customer
from data import build_stall
from delivery import HomeDelivery, Pickup
from exceptions import (HawkerHubError, InvalidPaymentError, InvalidQuantityError,
                        ItemNotFoundError)
from payment import CardPayment, CashPayment, QRPayment
from tour import oop_tour

BASE = os.path.dirname(os.path.abspath(__file__))
web = Flask(__name__, static_folder=os.path.join(BASE, "static"), static_url_path="/static")

stall = build_stall()
customer = Customer("Guest", "0123456789", "guest@example.com")
state = {"order": None}
CATEGORY = {"NoodleDish": "Noodles", "Food": "Rice & Mains", "Drinks": "Drinks"}
DELIVERY_FEE = 3.0


# ---------- helpers ----------
def cart_json():
    order = state["order"]
    lines = [] if order is None else [
        {"id": l.item.item_id, "name": l.item.item_name, "qty": l.quantity,
         "subtotal": l.subtotal} for l in order.items]
    return {"lines": lines, "items_total": sum(l["subtotal"] for l in lines),
            "delivery_fee": DELIVERY_FEE}


def find_item(item_id):
    for m in stall.view_menu():
        if m.item_id == item_id:
            return m
    raise ItemNotFoundError("No such menu item.")


def photo_url(item_id):
    path = os.path.join(BASE, "static", "images", f"{item_id}.jpg")
    return f"/static/images/{item_id}.jpg" if os.path.exists(path) else ""


def fail(error, code=400):
    return jsonify(error=str(error)), code


# ---------- pages ----------
@web.route("/")
def index():
    return send_from_directory(web.static_folder, "index.html")


# ---------- API ----------
@web.route("/api/menu")
def api_menu():
    return jsonify([{"id": m.item_id, "name": m.item_name, "price": m.price,
                     "desc": m.description, "category": CATEGORY[type(m).__name__],
                     "detail": m.display_item().split("|", 1)[1].strip(),
                     "prep": m.prepare(), "img": photo_url(m.item_id)}
                    for m in stall.view_menu()])


@web.route("/api/cart")
def api_cart():
    return jsonify(cart_json())


@web.route("/api/cart/add", methods=["POST"])
def api_add():
    try:
        d = request.get_json(silent=True) or {}
        item = find_item(d.get("id"))
        if state["order"] is None:
            state["order"] = customer.place_order()
        state["order"].add_item(item, d.get("qty"))
        return jsonify(cart_json())
    except HawkerHubError as e:                          # [R8] never crash
        return fail(e)


@web.route("/api/cart/remove", methods=["POST"])
def api_remove():
    try:
        d = request.get_json(silent=True) or {}
        if state["order"] is None:
            raise ItemNotFoundError("Your cart is empty.")
        state["order"].remove_item(find_item(d.get("id")))
        return jsonify(cart_json())
    except HawkerHubError as e:
        return fail(e)


@web.route("/api/checkout", methods=["POST"])
def api_checkout():
    order = state["order"]
    try:
        d = request.get_json(silent=True) or {}
        if order is None or not order.items:
            raise InvalidQuantityError("Your cart is empty.")
        customer.update_contact(d.get("phone", ""), customer.email)
        if d.get("delivery") == "home":
            order.delivery = HomeDelivery("D" + order.order_id,
                                          d.get("address") or "No address", DELIVERY_FEE)
            order.delivery.assign_rider("Ali")
        else:
            order.delivery = Pickup("D" + order.order_id, "Stall counter", "15 min")
        total, pid = order.calculate_total(), "P" + order.order_id
        detail, method = str(d.get("detail", "")).strip(), d.get("method")
        if method == "Cash":
            try:
                payment = CashPayment(pid, total, float(detail))
            except ValueError:
                raise InvalidPaymentError("Enter the cash amount as a number.")
        elif method == "Card":
            payment = CardPayment(pid, total, detail)
        elif method == "QR":
            payment = QRPayment(pid, total, detail)
        else:
            raise InvalidPaymentError("Choose a payment method.")
        result = payment.make_payment()                  # [R6] polymorphism
        order.payment = payment
        order.update_status("paid")
        state["order"] = None
        return jsonify(receipt={"order_id": order.order_id, "total": total, "result": result,
                                "delivery": order.delivery.display_delivery_info(),
                                "lines": [l.display_item() for l in order.items]})
    except HawkerHubError as e:
        if order is not None:
            order.delivery = None
        return fail(e)


@web.route("/api/history")
def api_history():
    return jsonify([{"id": o.order_id, "status": o.status, "total": o.calculate_total(),
                     "payment": o.payment.display_payment() if o.payment else "-",
                     "lines": [l.display_item() for l in o.items]}
                    for o in customer.get_order_history() if o.status == "paid"])


@web.route("/api/tour")
def api_tour():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        oop_tour(stall)
    return jsonify(text=buf.getvalue())


# ---------- server control ----------
def start_server(open_browser=True):
    """Start the website on a free local port; returns (server, url)."""
    server = make_server("127.0.0.1", 0, web, threaded=True)
    url = f"http://127.0.0.1:{server.server_port}"
    threading.Thread(target=server.serve_forever, daemon=True).start()
    if open_browser:
        try:
            webbrowser.open(url)
        except Exception:
            pass
    return server, url
