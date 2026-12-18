"""
Name: Anjali Nandanwar
Roll Number: RU-25-10205
Unit: 2
Question Number: 2.1
"""

from billing_utils import generate_invoice

INVENTORY = {
    "P101": {"name": "USB-C Cable", "category": "Electronics", "price": 350.0, "stock": 25},
    "P102": {"name": "Notebook", "category": "Stationery", "price": 120.0, "stock": 40},
    "P103": {"name": "Desk Lamp", "category": "Home", "price": 1450.0, "stock": 10},
    "P104": {"name": "Mechanical Keyboard", "category": "Electronics", "price": 3200.0, "stock": 8},
}

PROMO_CATEGORIES = {"Electronics", "Fitness"}


def main() -> None:
    cart: list[dict] = []
    while True:
        print("\nAvailable Items:")
        for code, info in INVENTORY.items():
            print(f"  {code}: {info['name']} [{info['category']}] - ₹{info['price']} (Stock: {info['stock']})")

        code = input("Enter product code to add (or 'checkout'): ").strip().upper()
        if code == "CHECKOUT":
            break
        if code not in INVENTORY:
            print("Invalid code.")
            continue

        try:
            qty = int(input("Quantity: ").strip())
        except ValueError:
            print("Enter a valid number.")
            continue

        if qty <= 0 or qty > INVENTORY[code]["stock"]:
            print("Invalid or insufficient stock.")
            continue

        INVENTORY[code]["stock"] -= qty
        cart.append({"code": code, "qty": qty})
        print(f"Added {qty} x {INVENTORY[code]['name']}.")

    if not cart:
        print("Cart is empty.")
        return

    print("\n" + generate_invoice(cart, INVENTORY, PROMO_CATEGORIES))


if __name__ == "__main__":
    main()