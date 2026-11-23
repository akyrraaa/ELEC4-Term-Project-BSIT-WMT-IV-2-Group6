class MenuItem:
    """A single item on the menu."""

    def __init__(self, item_id, name, price, available=True):
        self.item_id = item_id
        self.name = name
        self.price = price
        self.available = available


class Order:
    """Holds the cart and does all the order computations."""

    def __init__(self, menu):
        self.menu = {item.item_id: item for item in menu}
        self.cart = {}  # item_id -> quantity

    def add_item(self, item_id, quantity):
        # Validate quantity
        try:
            quantity = int(quantity)
        except (TypeError, ValueError):
            raise ValueError("Quantity must be a whole number.")
        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0.")

        # Validate item
        item = self.menu.get(item_id)
        if item is None:
            raise ValueError("Please select an item from the menu.")
        if not item.available:
            raise ValueError(f"Sorry, {item.name} is unavailable.")

        self.cart[item_id] = self.cart.get(item_id, 0) + quantity
        return item

    def remove_item(self, item_id):
        if item_id not in self.cart:
            raise ValueError("That item is not in your order.")
        del self.cart[item_id]

    def reset(self):
        self.cart.clear()

    def get_lines(self):
        """Return a list of cart lines: name, price, quantity, line total."""
        lines = []
        for item_id, qty in self.cart.items():
            item = self.menu[item_id]
            lines.append({
                "item_id": item_id,
                "name": item.name,
                "price": item.price,
                "quantity": qty,
                "line_total": item.price * qty,
            })
        return lines

    def calculate_total(self):
        return sum(line["line_total"] for line in self.get_lines())
