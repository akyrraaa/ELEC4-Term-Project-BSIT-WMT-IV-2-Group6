# Mini Food Ordering System

**ELEC 4 | Python Programming — Term Project**
**Project choice:** Option E — Mini Food Ordering System

## Overview
**Problem:** Ordering food by hand makes it easy to miscount quantities and totals.

**Objective:** Build a small web application where a customer can pick menu items, enter a quantity, and instantly see an order summary with line totals and a grand total.

**How it works:**
- The user selects an item and quantity in an HTML form.
- Flask receives the form in a POST route and passes the data to a Python object.
- The `Order` class validates the input, updates the cart, and computes the totals.
- Jinja2 templates display the menu, the cart, and the results.

**Technologies used:** Python 3, Flask, HTML, Jinja2, custom CSS, and Object-Oriented Programming (`MenuItem` and `Order` classes in `models.py`). The menu data is stored in `menu.json`.

## Group / Members
**Section:** BSIT WMT IV-2

- Cayabyab, Relynne Keith A.
- Dela Peña, Hazel B.
- Laguardia, Arjel Joseph D
- Tagum, Kreshille G.
- Terrado, Mailene D.G

## Minimum Features
- **Menu with fixed prices.** The app shows six menu items. One of them, Leche Flan, is marked as unavailable.

  | Item | Price | Status |
  |------|-------|--------|
  | Chicken Adobo | ₱85 | Available |
  | Pork Sinigang | ₱95 | Available |
  | Pancit Canton | ₱60 | Available |
  | Lumpiang Shanghai | ₱50 | Available |
  | Halo-Halo | ₱70 | Available |
  | Leche Flan | ₱45 | Unavailable |

- **Add to order.** The user chooses an item and enters a positive whole-number quantity. Adding the same item again increases its quantity.
- **Order summary.** The order shows each item with its price, quantity, line total (price × quantity), and the grand total.
- **Remove and Clear order.** A Remove button deletes one item line, and Clear order empties the whole cart.
- **Input validation.** The app rejects unavailable items, quantity 0, negative numbers, decimals, blank values, and non-numeric values. It shows a readable pop-up message instead of crashing.

## Setup and Run Commands
**Requirements:** Python 3 and a terminal (Windows / VS Code).

1. Open the project folder in VS Code, then open the terminal.
2. Run these commands one by one:
```
py -m venv .venv
.venv\Scripts\activate
python -m pip install flask
python app.py
```
3. Open http://127.0.0.1:5000 in a browser.
4. Press `Ctrl + C` in the terminal to stop the server.

If using Git Bash, activate with `source .venv/Scripts/activate` instead.

## How to Use
1. Look at the **Menu** to see the available items and prices.
2. In **Add to order**, choose an item from the dropdown and type a quantity.
3. Click **Add to order**. A message appears, and the item shows in **Your order** with its line total.
4. Repeat for other items. The **Grand total** updates automatically.
5. If the input is invalid (for example quantity 0 or an unavailable item), a message explains what went wrong, and the order stays unchanged.
6. Click **Remove** to delete one item, or **Clear order** to start over.

## Tests
The tests were done manually in the browser. They cover a valid case, invalid cases, and boundary cases. The order is cleared before each test, so every total starts from zero. Screenshots of each case are included in the PDF documentation.

| # | Test case | Input | Expected result |
|---|-----------|-------|-----------------|
| 1 | Line total | Lumpiang Shanghai (₱50), quantity 2 | Line total is ₱100.00 |
| 2 | Grand total | Chicken Adobo (₱85) x 1 and Pork Sinigang (₱95) x 2 | Grand total is ₱275.00 |
| 3 | Quantity zero | Any available item, quantity 0 | Rejected with a readable message |
| 4 | Non-numeric quantity | Any available item, quantity abc | Rejected with a readable message |
| 5 | Unavailable item | Leche Flan, quantity 1 | Rejected: "Sorry, Leche Flan is unavailable." |
| 6 | Remove and reset | Click Remove on one item, then Clear order | Item is removed, then the order is empty |

## Known Limitations
- Orders are stored in memory only. The order resets when the application restarts.
- There is a single shared order for everyone using the app (no login or user sessions).
- The menu is read from `menu.json`. It is not loaded from an API. To change the menu, edit the file and restart the server.
- There is no database and no deployment.

## Repository Contributors
- Cayabyab, Relynne Keith A.
- Dela Peña, Hazel B.
- Laguardia, Arjel Joseph D
- Tagum, Kreshille G.
- Terrado, Mailene D.G