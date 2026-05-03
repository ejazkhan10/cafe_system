import datetime

from . import data
from .data import MENU, ORDERS
from . import validators
from .menu import display_menu


def place_order() -> None:
    print("\n--- Place Order ---")
    display_menu()

    raw_customer = input("  Your name: ")
    customer = validators.validate_name(raw_customer)
    if customer is None:
        print("  [ERROR] Name cannot be blank.")
        return

    raw_item = input("  Item to order: ")
    item_name = validators.validate_name(raw_item)
    if item_name is None:
        print("  [ERROR] Item name cannot be blank.")
        return

    key = item_name.lower()
    if key not in MENU:
        print(f"  [ERROR] '{item_name}' is not on the menu. Try searching first.")
        return

    item = MENU[key]

    if not item["available"]:
        print(f"  [SORRY] '{item['display_name']}' is currently out of stock.")
        return

    raw_qty = input("  Quantity: ")
    qty = validators.validate_positive_int(raw_qty)

    if qty is None or qty < 1:
        print("  [ERROR] Quantity must be a whole number of 1 or more.")
        return

    if qty > item["stock"]:
        print(
            f"  [ERROR] Only {item['stock']} unit(s) of "
            f"'{item['display_name']}' available; cannot order {qty}."
        )
        return

    total = item["price"] * qty
    print(f"\n  Item    : {item['display_name']}")
    print(f"  Qty     : {qty}")
    print(f"  Total   : £{total:.2f}")
    confirm = input("  Confirm order? (y/n): ").strip().lower()

    if confirm != "y":
        print("  Order cancelled — nothing was charged.")
        return

    item["stock"]     -= qty
    item["available"]  = item["stock"] > 0

    # Mutate via module reference so the shared counter is updated for all callers
    order_id = data._next_order_id
    data._next_order_id += 1

    ORDERS[order_id] = {
        "customer":  customer,
        "item":      key,
        "item_name": item["display_name"],
        "qty":       qty,
        "total":     total,
        "status":    "Pending",
        "placed_at": datetime.datetime.now()
    }

    print(f"\n  [OK] Order placed! Your order ID is #{order_id}.")
    print(f"       Please keep this number — you will need it to collect your order.\n")


def view_orders(status_filter: str | None = None) -> None:
    label = f"Orders — {status_filter}" if status_filter else "All Orders"
    print(f"\n{'=' * 80}")
    print(f"  {label}")
    print("=" * 80)

    orders_to_show = [
        (oid, o) for oid, o in ORDERS.items()
        if status_filter is None or o["status"] == status_filter
    ]

    if not orders_to_show:
        print("  No orders to display.")
    else:
        for order_id, order in orders_to_show:
            ts    = order["placed_at"].strftime("%H:%M:%S")
            extra = ""

            if "completed_at" in order:
                extra = f" | Done: {order['completed_at'].strftime('%H:%M:%S')}"
            elif "cancelled_at" in order:
                extra = f" | Cancelled: {order['cancelled_at'].strftime('%H:%M:%S')}"

            print(
                f"  #{order_id:<5} | {order['customer']:<15} | "
                f"{order['item_name']:<22} x{order['qty']:<3} "
                f"£{order['total']:.2f} | "
                f"{order['status']:<10} | {ts}{extra}"
            )

    print("=" * 80 + "\n")


def complete_order() -> None:
    print("\n--- Complete Order ---")
    view_orders("Pending")

    raw_id = input("  Enter Order ID to mark as completed: #")
    order_id_val = validators.validate_positive_int(raw_id)

    if order_id_val is None:
        print("  [ERROR] Order ID must be a positive whole number.")
        return

    if order_id_val not in ORDERS:
        print(f"  [ERROR] No order found with ID #{order_id_val}.")
        return

    order = ORDERS[order_id_val]

    if order["status"] != "Pending":
        print(f"  [ERROR] Order #{order_id_val} is already '{order['status']}' and cannot be changed.")
        return

    restore_raw = input("  Restore stock for this item? (y/n): ").strip().lower()
    restore = restore_raw == "y"

    if restore:
        key = order["item"]
        MENU[key]["stock"]    += order["qty"]
        MENU[key]["available"] = True

    order["status"]       = "Completed"
    order["completed_at"] = datetime.datetime.now()

    note = f" (stock for '{order['item_name']}' restored)" if restore else ""
    print(f"  [OK] Order #{order_id_val} for {order['customer']} marked as Completed.{note}")


def cancel_order() -> None:
    print("\n--- Cancel Order ---")
    view_orders("Pending")

    raw_id = input("  Enter Order ID to cancel: #")
    order_id_val = validators.validate_positive_int(raw_id)

    if order_id_val is None:
        print("  [ERROR] Order ID must be a positive whole number.")
        return

    if order_id_val not in ORDERS:
        print(f"  [ERROR] No order found with ID #{order_id_val}.")
        return

    order = ORDERS[order_id_val]

    if order["status"] != "Pending":
        print(f"  [ERROR] Order #{order_id_val} is already '{order['status']}' and cannot be cancelled.")
        return

    key = order["item"]
    MENU[key]["stock"]    += order["qty"]
    MENU[key]["available"] = True

    order["status"]       = "Cancelled"
    order["cancelled_at"] = datetime.datetime.now()

    print(
        f"  [OK] Order #{order_id_val} cancelled. "
        f"{order['qty']} unit(s) of '{order['item_name']}' returned to stock."
    )
