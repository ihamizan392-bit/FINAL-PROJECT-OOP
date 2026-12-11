# Hawker Ready Hub

## Run it
- **Anaconda Prompt:** `cd` into this folder, then `python main.py`
- **Jupyter (Anaconda Navigator):** open `run_in_jupyter.ipynb` and run the cell
Needs Flask (included with Anaconda; otherwise `pip install flask`).

## Files
| File | What it holds |
|---|---|
| `exceptions.py` | `HawkerHubError` + child exceptions [R8] |
| `menu_item.py` | `MenuItem` (abstract), `Food`, `NoodleDish`, `Drinks` [R2 R3 R4 R5 R7] |
| `payment.py` | `Payment` (abstract), `CashPayment`, `CardPayment`, `QRPayment` |
| `delivery.py` | `DeliveryMethod` (abstract), `Pickup`, `HomeDelivery` |
| `order.py` | `OrderItem`, `CustomerOrder` |
| `customer.py`, `stall.py` | `Customer`, `Stall` |
| `data.py` | `build_stall()` sample menu |
| `tour.py` | `oop_tour()` prints R1-R10 [DNA rules A and B go here] |
| `web_app.py` | Flask server and JSON API (kept separate from the classes) [R9] |
| `main.py` | entry point |
| `static/index.html`, `style.css`, `app.js` | the website |
| `static/images/*.jpg` | menu photos (named by item id, e.g. `F01.jpg`) |
