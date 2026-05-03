from . import validators
from .data import MENU


def add_menu_item() -> None:
    print("\n--- Add Menu Item ---")

    raw_name = input("  Enter item name: ")
    name = validators.validate_name(raw_name)
    if name is None:
        print("  [ERROR] Item name cannot be blank.")
        return

    key = name.lower()

    if key in MENU:
        print(f"  [ERROR] '{name}' is already on the menu. Use 'Update Stock' to change stock.")
        return

    raw_price = input("  Enter price (£): ")
    price = validators.validate_positive_float(raw_price)
    if price is None:
        print("  [ERROR] Price must be a positive number (e.g. 2.50).")
        return

    raw_stock = input("  Enter stock quantity: ")
    stock = validators.validate_positive_int(raw_stock)
    if stock is None:
        print("  [ERROR] Stock must be a whole number of 0 or more.")
        return

    MENU[key] = {
        "display_name": name,
        "price":        price,
        "stock":        stock,
        "available":    stock > 0
    }

    status = "In stock" if stock > 0 else "Out of stock"
    print(f"  [OK] '{name}' added — £{price:.2f}, {stock} unit(s) ({status}).")


def update_stock() -> None:
    print("\n--- Update Stock ---")
    display_menu()

    raw_name = input("  Enter item name to update: ")
    name = validators.validate_name(raw_name)
    if name is None:
        print("  [ERROR] Item name cannot be blank.")
        return

    key = name.lower()
    if key not in MENU:
        print(f"  [ERROR] '{name}' is not on the menu.")
        return

    raw_qty = input("  Enter new stock quantity: ")
    qty = validators.validate_positive_int(raw_qty)
    if qty is None:
        print("  [ERROR] Stock must be a whole number of 0 or more.")
        return

    MENU[key]["stock"]     = qty
    MENU[key]["available"] = qty > 0

    status = "In stock" if qty > 0 else "Out of stock"
    print(f"  [OK] '{MENU[key]['display_name']}' stock updated to {qty} ({status}).")


def display_menu() -> None:
    print("\n" + "=" * 62)
    print(f"  {'☕  CAFE MENU':^58}")
    print("=" * 62)

    if not MENU:
        print("  (No items on the menu yet)")
    else:
        print(f"  {'Item':<28} {'Price':>7}   {'Availability'}")
        print("  " + "-" * 55)

        for key in sorted(MENU):
            item   = MENU[key]
            status = f"In stock ({item['stock']})" if item["available"] else "Out of stock"
            print(f"  {item['display_name']:<28} £{item['price']:>5.2f}   {status}")

    print("=" * 62 + "\n")


def search_item() -> None:
    print("\n--- Search Menu ---")
    query = input("  Search for: ").strip().lower()

    if not query:
        print("  [ERROR] Please enter a search term.")
        return

    matches = [MENU[k] for k in MENU if query in k]

    if not matches:
        print(f"  No items found matching '{query}'.")
    else:
        print(f"\n  Results for '{query}':")
        print(f"  {'Item':<28} {'Price':>7}   {'Availability'}")
        print("  " + "-" * 55)

        for item in matches:
            status = f"In stock ({item['stock']})" if item["available"] else "Out of stock"
            print(f"  {item['display_name']:<28} £{item['price']:>5.2f}   {status}")
        print()


def load_demo_data() -> None:
    sample_items = [
        ("Biryani",          2.50, 20),
        ("Chinese Rice",     3.20, 15),
        ("Cappuccino",       3.50, 10),
        ("Latte",            3.50, 12),
        ("Chai",             3.80,  8),
        ("Croissant",        2.80, 10),
        ("Blueberry Muffin", 2.50,  6),
        ("Avocado Toast",    7.50,  5),
        ("Granola Bowl",     6.00,  4),
        ("Orange Juice",     3.00,  0),
    ]

    for name, price, stock in sample_items:
        key = name.lower()
        MENU[key] = {
            "display_name": name,
            "price":        price,
            "stock":        stock,
            "available":    stock > 0
        }

    print(f"  [INFO] Demo menu loaded — {len(sample_items)} items added.\n")
