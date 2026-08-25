"""
THE GRAND PLATE - Receipts
===========================
Turns a finished bill into printed-receipt text, and saves it to a file.

Saved as plain .txt so it needs no extra library, opens on any computer,
and prints straight from Notepad.
"""

import os
from datetime import datetime

WIDTH = 44                      # characters across, like a real till roll
RECEIPTS_FOLDER = "receipts"


def _centre(text):
    return text.center(WIDTH)


def _rule(char="-"):
    return char * WIDTH


def _line(left, right):
    """Left text and right text pushed to opposite edges of the receipt."""
    gap = WIDTH - len(left) - len(right)
    return left + " " * max(gap, 1) + right


def build_receipt_text(bill):
    """
    Build the receipt as one block of text.

    `bill` is a dictionary holding: bill_no, datetime, customer_name,
    customer_phone, items (the cart snapshot), subtotal, gst, grand_total.
    """
    lines = []
    lines.append(_rule("="))
    lines.append(_centre("THE GRAND PLATE"))
    lines.append(_centre("Restaurant & Cafe"))
    lines.append(_centre("Ahmedabad, Gujarat"))
    lines.append(_rule("="))
    lines.append("")

    lines.append(_line(f"Bill No: {bill['bill_no']}",
                       bill["datetime"].strftime("%d-%m-%Y")))
    lines.append(_line(f"Customer: {bill['customer_name'][:20]}",
                       bill["datetime"].strftime("%H:%M")))
    lines.append(f"Phone: {bill['customer_phone']}")
    lines.append("")
    lines.append(_rule())

    # Column headings
    lines.append(f"{'ITEM':<22}{'QTY':>4}{'RATE':>8}{'AMOUNT':>10}")
    lines.append(_rule())

    for row in bill["items"]:
        name = row["name"][:22]
        amount = row["price"] * row["quantity"]
        lines.append(
            f"{name:<22}{row['quantity']:>4}{row['price']:>8}{amount:>10.2f}")

    lines.append(_rule())
    lines.append("")

    lines.append(_line("Subtotal", f"Rs {bill['subtotal']:.2f}"))
    lines.append(_line("GST (5%)", f"Rs {bill['gst']:.2f}"))
    lines.append(_rule())
    lines.append(_line("GRAND TOTAL", f"Rs {bill['grand_total']:.2f}"))
    lines.append(_rule("="))
    lines.append("")

    lines.append(_centre("Thank you for dining with us!"))
    lines.append(_centre("Please visit again"))
    lines.append("")
    lines.append(_centre("* * *"))

    return "\n".join(lines)


def build_filename(bill):
    """
    GP-1013_20260824-1542.txt

    Bill number first so files sort in order, then date and time so two
    bills can never overwrite each other.
    """
    stamp = bill["datetime"].strftime("%Y%m%d-%H%M")
    return f"{bill['bill_no']}_{stamp}.txt"


def save_receipt(bill, folder=RECEIPTS_FOLDER):
    """
    Save the receipt to a file.

    Returns (success, message):
        (True,  "receipts/GP-1013_....txt")   on success
        (False, "reason it failed")           on failure

    We return the problem instead of crashing, so a save failure during the
    exhibition shows a calm message rather than closing the application.
    """
    try:
        os.makedirs(folder, exist_ok=True)     # creates the folder if missing
        path = os.path.join(folder, build_filename(bill))
        with open(path, "w", encoding="utf-8") as f:
            f.write(build_receipt_text(bill))
        return True, path
    except PermissionError:
        return False, "No permission to write to the receipts folder."
    except (OSError, ValueError) as error:
        # OSError  - disk full, folder blocked, path missing
        # ValueError - a malformed path (this one is NOT an OSError, so it
        #              would otherwise escape and close the application)
        return False, f"Could not save the receipt: {error}"


def make_bill(bill_no, customer_name, customer_phone, items, totals):
    """Bundle everything the receipt needs into one dictionary."""
    return {
        "bill_no": bill_no,
        "datetime": datetime.now(),
        "customer_name": customer_name,
        "customer_phone": customer_phone,
        "items": items,
        "subtotal": totals["subtotal"],
        "gst": totals["gst"],
        "grand_total": totals["grand_total"],
    }
