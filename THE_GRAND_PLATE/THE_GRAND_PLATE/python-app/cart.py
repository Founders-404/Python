"""
THE GRAND PLATE - Cart
=======================
The cart is a dictionary. The key is the item's id, the value is a small
dictionary holding that item's details plus how many were ordered.

Using the id as the key (instead of a list) means "increase quantity" and
"remove" are direct lookups - we never have to search through a list.
"""


class Cart:

    def __init__(self):
        self.items = {}   # {item_id: {name, price, category, quantity}}

    # -- adding / removing ------------------------------------------------
    def add_item(self, item):
        """Add one of an item. If it's already in the cart, add to its count."""
        item_id = item["id"]
        if item_id in self.items:
            self.items[item_id]["quantity"] += 1
        else:
            self.items[item_id] = {
                "id": item_id,
                "name": item["name"],
                "price": item["price"],
                "category": item["category"],
                "quantity": 1,
            }

    def increase(self, item_id):
        if item_id in self.items:
            self.items[item_id]["quantity"] += 1

    def decrease(self, item_id):
        """
        Remove one. If that would take the count to zero, remove the row
        entirely - a cart line showing "0" makes no sense.
        """
        if item_id not in self.items:
            return
        self.items[item_id]["quantity"] -= 1
        if self.items[item_id]["quantity"] <= 0:
            del self.items[item_id]

    def remove(self, item_id):
        """Remove a line completely, whatever its quantity."""
        self.items.pop(item_id, None)

    def clear(self):
        self.items.clear()

    # -- reading ----------------------------------------------------------
    def is_empty(self):
        return len(self.items) == 0

    def total_quantity(self):
        """Total number of dishes ordered (3 naans counts as 3)."""
        return sum(row["quantity"] for row in self.items.values())

    def line_total(self, item_id):
        row = self.items[item_id]
        return row["price"] * row["quantity"]

    def subtotal(self):
        """Add up price x quantity for every line."""
        return sum(row["price"] * row["quantity"] for row in self.items.values())

    def rows(self):
        """The cart lines, in the order they were added."""
        return list(self.items.values())

    def snapshot(self):
        """
        A frozen copy of the cart, used when the bill is generated.

        This matters: the receipt must show what was ordered at that moment,
        even though the cart gets cleared straight afterwards for the next
        customer. Copying each row means later changes can't affect it.
        """
        return [dict(row) for row in self.items.values()]
