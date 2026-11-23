import json
from pathlib import Path

from flask import Flask, render_template, request, redirect, url_for, flash
from models import MenuItem, Order

app = Flask(__name__)
app.secret_key = "dev-only-change-me"


def load_menu():
    """Read the menu from menu.json and build MenuItem objects."""
    path = Path(__file__).parent / "menu.json"
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return [
        MenuItem(d["id"], d["name"], d["price"], d.get("available", True))
        for d in data
    ]


MENU = load_menu()

order = Order(MENU)  # in-memory, resets when the server restarts


@app.route("/")
def index():
    return render_template(
        "index.html",
        menu=MENU,
        lines=order.get_lines(),
        total=order.calculate_total(),
    )


@app.route("/add", methods=["POST"])
def add():
    try:
        item_id = int(request.form.get("item_id", ""))
    except ValueError:
        item_id = None
    try:
        item = order.add_item(item_id, request.form.get("quantity", ""))
        flash(f"Added {item.name} to your order.", "success")
    except ValueError as error:
        flash(str(error), "error")
    return redirect(url_for("index"))


@app.route("/remove/<int:item_id>", methods=["POST"])
def remove(item_id):
    try:
        order.remove_item(item_id)
        flash("Item removed.", "success")
    except ValueError as error:
        flash(str(error), "error")
    return redirect(url_for("index"))


@app.route("/reset", methods=["POST"])
def reset():
    order.reset()
    flash("Order cleared.", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
