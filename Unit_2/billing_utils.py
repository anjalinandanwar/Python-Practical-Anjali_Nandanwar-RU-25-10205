"""
Name: Anjali Nandanwar
Roll Number: RU-25-10205
Unit: 2
Question Number: 2.1 (Helper Module)
"""

from datetime import datetime
import math


def calculate_subtotal(cart: list[dict], inventory: dict) -> float:
    return sum(inventory[item["code"]]["price"] * item["qty"] for item in cart)


def get_discount_rate(subtotal: float) -> float:
    if subtotal >= 5000:
        return 0.15
    if subtotal >= 2000:
        return 0.10
    if subtotal >= 1000:
        return 0.05
    return 0.0


def generate_invoice(cart: list[dict], inventory: dict, promo_categories: set[str], gst_rate: float = 0.18) -> str:
    subtotal = calculate_subtotal(cart, inventory)
    discount_rate = get_discount_rate(subtotal)
    discount_amt = round(subtotal * discount_rate, 2)
    taxable_amt = subtotal - discount_amt
    gst_amt = round(taxable_amt * gst_rate, 2)
    total = math.ceil((taxable_amt + gst_amt) * 100) / 100

    purchased_cats = {inventory[item["code"]]["category"] for item in cart}
    promo_overlap = purchased_cats & promo_categories
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    lines = [
        "=" * 48,
        f"INVOICE | {timestamp}",
        "-" * 48,
    ]
    for item in cart:
        info = inventory[item["code"]]
        line_total = info["price"] * item["qty"]
        lines.append(f"{info['name']} (x{item['qty']}) - ₹{line_total:.2f}")
    lines.extend([
        "-" * 48,
        f"Categories Purchased : {sorted(purchased_cats)}",
        f"Promo Matched        : {sorted(promo_overlap)}",
        f"Subtotal             : ₹{subtotal:.2f}",
        f"Discount ({int(discount_rate*100)}%)      : -₹{discount_amt:.2f}",
        f"GST ({int(gst_rate*100)}%)           : +₹{gst_amt:.2f}",
        f"Total Payable        : ₹{total:.2f}",
        "=" * 48,
    ])
    return "\n".join(lines)