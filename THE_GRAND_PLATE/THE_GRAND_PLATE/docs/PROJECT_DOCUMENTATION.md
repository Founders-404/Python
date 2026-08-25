# PROJECT DOCUMENTATION

---

## Project Title

**THE GRAND PLATE — Restaurant & Café Billing System**
A desktop restaurant billing and point-of-sale application built in Python.

---

## Objective

To build a working desktop billing application that a small restaurant could
actually use at its counter — one that lets a cashier browse a menu, build a
customer's order, calculate the bill including GST automatically, and produce
a printable receipt that is saved to the computer.

A second objective was to make the interface look like real commercial
software rather than a typical beginner project, while keeping the code
underneath simple enough to explain line by line.

---

## Problem Statement

Many small restaurants and cafés still write bills by hand on a notepad or a
carbon-copy book. This causes real problems:

- **Calculation mistakes.** Adding up items and working out 5% GST by hand is
  slow and easy to get wrong, especially when the restaurant is busy.
- **Slow service.** Writing every item out by hand takes time at the counter.
- **Unprofessional bills.** Handwritten slips look untidy and are often
  unreadable.
- **No record.** Once the customer walks away with the only copy, the
  restaurant has no record of the sale.
- **Expensive alternatives.** Commercial POS systems cost a lot, need a
  monthly subscription, and usually need an internet connection.

---

## Proposed Solution

A free, offline desktop application that solves all five problems:

- The cashier taps dishes from an on-screen menu instead of writing them out.
- Every total — item totals, subtotal, GST, grand total — is calculated
  automatically, so arithmetic mistakes are impossible.
- A neat, professional receipt is produced instantly.
- Every receipt is saved automatically as a file on the computer, giving the
  restaurant a permanent record.
- It runs entirely offline on an ordinary laptop with no subscription, no
  internet, and no server.

---

## Key Features

- Browse a food menu organised into four categories
- Search the menu by dish name, filtering live as you type
- Filter by category, and combine search with category together
- Add dishes to the order with one click
- Increase or decrease the quantity of any item
- Remove an item from the order
- Live order panel showing every item and a running total
- Automatic subtotal, GST at 5%, and grand total
- Customer name and phone number, with input checking
- A professional printed-style receipt
- Receipts saved automatically as text files
- Bill numbers that keep counting up correctly, even after restarting
- "Clear Order" with a confirmation step so nothing is lost by accident
- "New Order" to reset everything for the next customer
- A dark, modern point-of-sale interface designed to be readable on a
  projector

---

## Technologies Used

| Technology | Why it is used |
|---|---|
| **Python 3** | The main programming language |
| **CustomTkinter** | The library that draws the modern dark interface |
| **Tkinter** | The window system CustomTkinter is built on (part of Python) |
| **`os` module** | Creating the receipts folder and counting saved files |
| **`datetime` module** | The date and time printed on each receipt |

**The only thing that needs installing is CustomTkinter:**

```
pip install customtkinter
```

Everything else is part of Python already.

---

## How the System Works

A plain-language walkthrough of one complete bill.

### Step 1 — The Menu

All thirteen dishes are stored in the program as a **list of dictionaries**.
Each dictionary holds one dish's id, name, category, price, description and
its category letter.

When you type in the search box or click a category, the program runs one
function called `filter_menu()`. That function looks at every dish and keeps
only the ones matching **both** the typed text **and** the chosen category.
The screen then clears the food cards and draws a new card for each dish that
matched. If nothing matched, a "No dishes found" message appears instead of a
blank space.

### Step 2 — The Cart

Clicking **Add** puts that dish into the cart. The cart is a **dictionary**
where the key is the dish's id number.

Storing it this way means that if the dish is already in the cart, the program
finds it instantly and adds 1 to its quantity instead of creating a duplicate
row. The **+** and **−** buttons change that quantity. If **−** is pressed
when the quantity is 1, the whole row is removed, because a row showing "0"
would make no sense.

### Step 3 — The Billing

Every single time the cart changes, the totals are recalculated from scratch
and redrawn — in the order panel and in the cards at the top of the screen.
Nothing is ever updated by hand, so the numbers can never fall out of step
with the cart.

### Step 4 — The Receipt

At checkout the cashier enters the customer's name and phone number. Both are
checked before continuing: the name cannot be blank and the phone must be a
valid 10-digit Indian mobile number. If something is wrong, a calm message
appears under that field.

When **Generate Bill** is pressed, the program takes a **snapshot** — a frozen
copy — of the cart and the totals. This matters: the receipt must show what
was ordered at that moment, even after the cart is emptied for the next
customer.

That snapshot is turned into receipt text and shown on screen on a light
"paper" background. Pressing **Save Receipt** writes exactly the same text to
a `.txt` file inside the `receipts` folder.

---

## The Billing Formula

Four simple steps:

### 1. Item total (for each dish)

```
item total = price × quantity
```

Example: Butter Naan at ₹60, quantity 2 → 60 × 2 = **₹120**

### 2. Subtotal

```
subtotal = all item totals added together
```

Example: Paneer Tikka ₹260 + Paneer Butter Masala ₹320 + Butter Naan ₹120
→ **₹700**

### 3. GST at 5%

```
GST = subtotal × 0.05
```

Example: 700 × 0.05 = **₹35.00**

### 4. Grand total

```
grand total = subtotal + GST
```

Example: 700 + 35 = **₹735.00**

In the code this is three short functions in `billing.py`:

```python
GST_RATE = 0.05

def calculate_gst(subtotal):
    return round(subtotal * GST_RATE, 2)

def calculate_grand_total(subtotal):
    return round(subtotal + calculate_gst(subtotal), 2)
```

`round(..., 2)` keeps the answer to two decimal places, because money only
goes down to paise.

---

## Project Architecture

The program is built in **three layers**, and information only flows one way:

```
   UI LAYER  ──uses──▶  LOGIC LAYER  ──reads──▶  DATA LAYER
  (screens)              (the maths)              (the menu)
```

- The **data layer** just holds facts — the menu.
- The **logic layer** does all the thinking — cart, totals, receipts. It does
  not know the screen exists; it only works with numbers and text.
- The **UI layer** only displays things. A button never does maths itself; it
  asks the logic layer and shows the answer.

This is why the maths can be tested on its own without opening the window.

### Folder and file structure

```
grand_plate_billing/
├── main.py                  Starts the application
├── app.py                   The window, the header, and screen switching
├── theme.py                 Every colour, font and spacing value
├── menu_data.py             The menu, and the search/filter function
├── cart.py                  The cart: add, increase, decrease, remove
├── billing.py               GST and total calculations, bill numbering
├── receipt.py               Builds the receipt text and saves the file
├── validation.py            Checks the customer's name and phone number
├── widgets.py               Reusable screen pieces (cards, buttons, banners)
├── screens/
│   ├── dashboard.py         Main screen: menu on the left, order on the right
│   ├── checkout.py          Customer details and the order summary
│   └── receipt_view.py      The finished receipt and the Save button
└── receipts/                Where saved receipts are stored
```

### What each file does, in one line

| File | Responsibility |
|---|---|
| `main.py` | The starting point — creates the app and opens the window |
| `app.py` | Builds the window and header, and swaps between the three screens |
| `theme.py` | One place holding every colour, font size and spacing value |
| `menu_data.py` | The list of dishes, plus the search and category filtering |
| `cart.py` | Remembers what the customer ordered and how many of each |
| `billing.py` | Works out GST, the grand total, and the next bill number |
| `receipt.py` | Lays out the receipt text and writes it to a file |
| `validation.py` | Says whether the typed name and phone number are acceptable |
| `widgets.py` | Screen pieces used in several places, so they aren't rewritten |
| `screens/` | The three screens the user actually sees |

---

## Limitations of the Current Version

Being honest about what this version does **not** do:

1. **The menu cannot be edited from inside the app.** To change a price or add
   a dish you must edit `menu_data.py`.
2. **Nothing is stored in a database.** The cart lives in memory only, so an
   order in progress is lost if the app is closed before the bill is made.
3. **No sales reports.** Receipts are saved, but the app cannot total up a
   day's sales.
4. **No real printing.** The receipt is saved as a text file which you then
   print from Notepad; the app does not talk to a printer directly.
5. **One fixed GST rate.** 5% is applied to everything. Real restaurants
   sometimes use different rates for different items.
6. **No discounts, service charge, or table numbers.**
7. **Single user, single computer.** It cannot be used from two counters at once.
8. **No undo.** Once an order is cleared, it is gone (which is why the app asks
   for confirmation first).
9. **Bill numbers depend on the receipts folder.** If saved receipts are
   deleted, numbering restarts from 1001.

---

## Possible Future Improvements

1. **An admin screen** to add, edit and delete menu items without touching code
2. **A database (SQLite)** to store all past orders properly
3. **Daily and monthly sales reports** with best-selling dishes
4. **Real PDF receipts** and direct printing
5. **Discounts and coupon codes**
6. **Table numbers and dine-in / takeaway modes**
7. **Different GST rates per category**
8. **A customer history** so regular customers are recognised by phone number
9. **Multiple payment methods** recorded on the bill (cash, card, UPI)
10. **Touchscreen support** for a proper counter terminal
11. **Editing an order after the bill is generated**
12. **A backup option** to copy all receipts to a pen drive

---

## Testing Summary

The parts of the program that do the thinking — the cart, the billing maths,
the validation and the receipt — were tested separately with automated tests
covering more than 60 cases, including:

- Adding an item that is already in the cart
- Pressing minus when the quantity is 1
- GST correctness across amounts from ₹0 to ₹999,999
- Rejecting blank names and invalid phone numbers
- Confirming the receipt totals exactly match the order panel
- Confirming the receipts folder is created automatically if missing
- Confirming a failed save shows a message instead of crashing

All tests pass.
