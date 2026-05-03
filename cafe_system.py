from modules.menu   import display_menu, search_item, add_menu_item, update_stock, load_demo_data
from modules.orders import place_order, complete_order, cancel_order, view_orders


BANNER = r"""
  ╔══════════════════════════════════════════╗
  ║              ☕ Ejaz Cafe                 ║
  ╚══════════════════════════════════════════╝
"""

MAIN_MENU = """
  ┌──────────────────────────────────────────┐
  │  CUSTOMER OPTIONS                        │
  │    1. Show Item Menu                     │
  │    2. Search for an item.                │
  │    3. Place an order                     │
  │                                          │
  │  STAFF/Admin OPTIONS                     │
  │    4. Mark an order fulfilled            │
  │    5. Cancel an order                    │
  │    6. Show all orders                    │
  │    7. Show pending orders only           │
  │    8. Add a new menu item                │
  │    9. Update item stock                  │
  │                                          │
  │    0. Quit                               │
  └──────────────────────────────────────────┘
"""


def main() -> None:
    print(BANNER)
    load_demo_data()

    handlers = {
        "1": display_menu,
        "2": search_item,
        "3": place_order,
        "4": complete_order,
        "5": cancel_order,
        "6": view_orders,
        "7": lambda: view_orders("Pending"),
        "8": add_menu_item,
        "9": update_stock,
    }

    while True:
        print(MAIN_MENU)
        choice = input("  Select an option (0–9): ").strip()

        if choice == "0":
            print("\n  Goodbye! Thanks for using the Corner Bean Cafe system. ☕\n")
            break
        elif choice in handlers:
            handlers[choice]()
        else:
            print(f"\n  [ERROR] '{choice}' is not a valid option. Please enter a number from 0 to 9.\n")


if __name__ == "__main__":
    main()
