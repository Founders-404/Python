"""
THE GRAND PLATE - Menu Data
============================
The whole menu is one plain Python list of dictionaries. No database.

Each item is a dictionary with these keys:
    id       - unique number used later as the cart key
    name     - dish name shown on the card
    category - which category it belongs to
    price    - price in Indian Rupees (int)
    desc     - one short line shown under the name
    veg      - True for vegetarian (drives the green/red dot)
    badge    - single letter shown in the card's circular icon badge

The filtering functions at the bottom are plain Python - they take a list in
and give a list back. They know nothing about the GUI, which is why they can
be tested on their own.
"""

# --- Category order as it appears in the filter bar -------------------------
CATEGORIES = ["Starters", "Main Course", "Beverages", "Desserts"]

# Letter shown inside each category's circular icon badge
CATEGORY_BADGE = {
    "Starters": "S",
    "Main Course": "M",
    "Beverages": "B",
    "Desserts": "D",
}

ALL = "All"  # the default filter pill


# --- The menu ---------------------------------------------------------------
MENU = [
    # ---- Starters ----
    {"id": 1, "name": "Paneer Tikka", "category": "Starters",
     "price": 260, "desc": "Char-grilled cottage cheese", "veg": True},
    {"id": 2, "name": "Veg Spring Rolls", "category": "Starters",
     "price": 190, "desc": "Crisp rolls, sweet chilli dip", "veg": True},
    {"id": 3, "name": "French Fries", "category": "Starters",
     "price": 140, "desc": "Salted golden fries", "veg": True},

    # ---- Main Course ----
    {"id": 4, "name": "Paneer Butter Masala", "category": "Main Course",
     "price": 320, "desc": "Cottage cheese in tomato gravy", "veg": True},
    {"id": 5, "name": "Veg Biryani", "category": "Main Course",
     "price": 280, "desc": "Basmati rice, spices, raita", "veg": True},
    {"id": 6, "name": "Dal Makhani", "category": "Main Course",
     "price": 260, "desc": "Slow-cooked black lentils", "veg": True},
    {"id": 7, "name": "Butter Naan", "category": "Main Course",
     "price": 60, "desc": "Tandoor bread, butter glaze", "veg": True},

    # ---- Beverages ----
    {"id": 8, "name": "Cold Coffee", "category": "Beverages",
     "price": 140, "desc": "Chilled coffee, whipped cream", "veg": True},
    {"id": 9, "name": "Fresh Lime Soda", "category": "Beverages",
     "price": 90, "desc": "Sweet or salted, on ice", "veg": True},
    {"id": 10, "name": "Masala Tea", "category": "Beverages",
     "price": 60, "desc": "Spiced Indian chai", "veg": True},

    # ---- Desserts ----
    {"id": 11, "name": "Gulab Jamun", "category": "Desserts",
     "price": 120, "desc": "Warm syrup dumplings, 2 pcs", "veg": True},
    {"id": 12, "name": "Ice Cream", "category": "Desserts",
     "price": 110, "desc": "Vanilla, chocolate or mango", "veg": True},
    {"id": 13, "name": "Brownie", "category": "Desserts",
     "price": 160, "desc": "Fudge brownie, hot chocolate", "veg": True},
]

# Fill in each item's badge letter from its category, so the two can never
# drift out of sync.
for _item in MENU:
    _item["badge"] = CATEGORY_BADGE.get(_item["category"], "?")


# ---------------------------------------------------------------------------
# Lookup + filtering  (plain functions, no GUI)
# ---------------------------------------------------------------------------

def get_item(item_id):
    """Find one menu item by its id. Returns None if not found."""
    for item in MENU:
        if item["id"] == item_id:
            return item
    return None


def filter_menu(query="", category=ALL):
    """
    Return the menu items matching BOTH the search text and the category.

    query    - text typed in the search box (case-insensitive, matches any
               part of the dish name). Empty text matches everything.
    category - "All", or one of the CATEGORIES.

    Because both conditions are applied to the same list, search and category
    filtering combine automatically - e.g. searching "paneer" while
    "Starters" is selected returns only Paneer Tikka.
    """
    query = query.strip().lower()
    results = []
    for item in MENU:
        matches_category = (category == ALL or item["category"] == category)
        matches_search = (query == "" or query in item["name"].lower())
        if matches_category and matches_search:
            results.append(item)
    return results
