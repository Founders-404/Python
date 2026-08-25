"""
THE GRAND PLATE - Billing Engine
=================================
All the money maths lives here, in plain functions.

    line total  = price x quantity
    subtotal    = all line totals added together
    GST         = 5% of subtotal
    grand total = subtotal + GST

Nothing in this file knows the GUI exists - it only works with numbers.
That is why it can be tested on its own.
"""

import os

GST_RATE = 0.05          # 5%
BILL_PREFIX = "GP"
FIRST_BILL_NUMBER = 1001


def calculate_gst(subtotal):
    """5% of the subtotal, rounded to 2 decimal places (paise)."""
    return round(subtotal * GST_RATE, 2)


def calculate_grand_total(subtotal):
    """Subtotal plus GST."""
    return round(subtotal + calculate_gst(subtotal), 2)


def calculate_totals(subtotal):
    """All three figures at once, so the panel and receipt can never differ."""
    return {
        "subtotal": round(subtotal, 2),
        "gst": calculate_gst(subtotal),
        "grand_total": calculate_grand_total(subtotal),
    }


def next_bill_number(receipts_folder):
    """
    Work out the next bill number by counting the receipt files already saved.

    This is how we get bill numbers that keep counting up across restarts
    without needing a database - the saved files are the record.
    """
    try:
        if not os.path.isdir(receipts_folder):
            return FIRST_BILL_NUMBER
        saved = [f for f in os.listdir(receipts_folder) if f.endswith(".txt")]
        return FIRST_BILL_NUMBER + len(saved)
    except OSError:
        # If the folder can't be read, start fresh rather than crash.
        return FIRST_BILL_NUMBER


def format_bill_number(number):
    """1013 -> 'GP-1013'"""
    return f"{BILL_PREFIX}-{number}"
