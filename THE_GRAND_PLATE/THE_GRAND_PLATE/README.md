# THE GRAND PLATE — Restaurant & Café Billing System

Two versions of the same billing system. Both produce identical receipts.

---

## HOW TO RUN

### Web version — open one file

Double-click **`web-app/index.html`**.

That's the whole thing. The HTML, the CSS and the JavaScript are all inside
that single file, so there is nothing to link up and nothing that can go
missing. It works even if you move it to your Desktop on its own.

### Python version — the main project

```
cd python-app
pip install customtkinter
python main.py
```

Every `.py` file sits in that one folder. There are no sub-folders, so the
imports cannot break.

> **Linux only:** if it complains about `tkinter`, run
> `sudo apt install python3-tk` first. Windows and macOS already have it.

---

## IMPORTANT — keep each folder together

Keep all the files inside `python-app/` in the **same folder**. If you move
`cart.py` somewhere else, `app.py` won't find it and the program won't start.

The web version is one single file, so it has no such problem.

---

## What's in here

```
THE_GRAND_PLATE/
├── README.md          ← this file
│
├── docs/              ← everything for the exhibition
│   ├── PROJECT_DOCUMENTATION.md   Full write-up
│   ├── DEMO_SCRIPT.md             15-step live demo script
│   ├── PRESENTATION.md            90-second and 45-second speeches
│   └── JUDGE_QUESTIONS.md         26 questions with answers
│
├── python-app/        ← the desktop application (12 files, one folder)
│   ├── main.py            Start here — run this
│   ├── app.py             The window, header and screen switching
│   ├── dashboard.py       Menu on the left, order panel on the right
│   ├── checkout.py        Customer details
│   ├── receipt_view.py    The finished receipt
│   ├── theme.py           Every colour, font and spacing value
│   ├── menu_data.py       The menu + search and filtering
│   ├── cart.py            Add, increase, decrease, remove
│   ├── billing.py         GST and totals
│   ├── receipt.py         Receipt text + saving to a file
│   ├── validation.py      Name and phone checking
│   ├── widgets.py         Reusable screen pieces
│   └── receipts/          Saved receipts appear here
│
└── web-app/
    └── index.html         The complete web version, all in one file
```

---

## How the files connect

### Python

`main.py` starts `app.py`. `app.py` builds the window and pulls in the three
screens. Each screen asks the logic files for answers:

```
main.py
   └── app.py
         ├── dashboard.py ──┐
         ├── checkout.py ───┼──> menu_data.py   (what's on the menu)
         └── receipt_view.py┤    cart.py        (what's been ordered)
                            ├──> billing.py     (GST and totals)
                            ├──> validation.py  (name and phone)
                            ├──> receipt.py     (building the receipt)
                            └──> theme.py       (colours and sizes)
                                 widgets.py     (buttons, cards, banners)
```

The important rule: **the logic files never import the screens.** Information
only flows one way. That's why the billing maths can be tested without ever
opening a window.

### Web

`index.html` contains the same parts in the same order, one after another
inside a single file:

```
index.html
   ├── <style>   theme (colours and sizes) + component styles
   ├── <body>    the three screens
   └── <script>  menu-data → cart → billing → validation → receipt → app
```

The script order matters, and it matches the Python dependency order: the
menu is defined before the cart uses it, the cart before billing, and `app`
last because it uses all the others.

---

## The billing formula

Identical in both versions:

```
item total  = price × quantity
subtotal    = sum of all item totals
GST         = subtotal × 0.05
grand total = subtotal + GST
```

---

## The one difference between the versions

A web page is not allowed to write files into a folder on your computer —
browsers block that on purpose, so a website can't fill your disk.

- The **Python app** saves receipts straight into `python-app/receipts/`, and
  works out the next bill number by counting the files already there.
- The **web app** downloads the receipt to your Downloads folder, and
  remembers the bill number in the browser.

The receipt text is exactly the same in both — I compared them
character by character.

---

## Which to demonstrate

**Show the Python app.** It's the real project, and you can open the
`receipts` folder in front of the judges to prove the file was saved.

**Keep `web-app/index.html` open in a browser tab** as a backup, in case the
install goes wrong on the day.

---

## Three roles, three different screens

Sign in as one of three jobs. Each sees only what that job needs.

| Username | PIN | Role | Lands on | Can do |
|---|---|---|---|---|
| `waiter` | `2222` | Order Taker | Take order | Take orders, see the kitchen queue |
| `cashier` | `1111` | Cashier | Kitchen queue | Everything above, plus take payment |
| `manager` | `1234` | Manager | Reports | Everything, plus the day's takings |

The navigation is built from the role's permission list, so an order taker
never even sees a Reports button. And if someone types their way to a screen
they aren't allowed, they're bounced back — the check happens when the screen
opens, not just when the button is drawn.

### How an order actually flows

This is the part worth explaining to a judge, because it's how a real
restaurant works:

```
ORDER TAKER              CASHIER                    MANAGER
    │                       │                          │
 builds order          sees it waiting            sees the totals
    │                       │                          │
 "Send to kitchen"      "Take payment"             Reports screen
    │                       │
    ▼                       ▼
 ORD-001 (pending)     GP-1001 (billed)
 no bill number        customer + GST + receipt
```

An order is created in two stages:

1. **Pending** — the order taker sends food to the kitchen. It gets an order
   number (`ORD-001`) and a time. It has **no** bill number and **no**
   customer name yet, because nobody has paid.
2. **Billed** — the cashier takes payment. Now it gets a bill number
   (`GP-1001`), the customer's details, GST and a receipt.

That split is the whole reason the roles make sense: **the order taker never
touches money, and the cashier never has to re-type the food.**

### The kitchen queue

Every pending order shows how long it has been waiting, updating itself every
15 seconds. The left edge is colour-coded:

| Colour | Waiting | Meaning |
|---|---|---|
| Green | under 10 min | Fine |
| Amber | 10–20 min | Watch it |
| Red | over 20 min | Chase it |

Oldest first, so the longest wait is always at the top. An order taker sees
the queue but gets "Cashier only" instead of a payment button.

**How the waiting time works** — a nice detail to mention: the program stores
*the time the order was placed*, never "5 minutes ago". The waiting time is
worked out fresh on every redraw. Storing "5 minutes ago" would be wrong a
minute later.

### The manager's reports

Revenue, orders billed, GST collected, orders still waiting, dishes sold,
average order value, and a best-sellers chart.

Every figure is added up from the order list itself. There are no separate
running totals kept anywhere, so the numbers can never drift out of step with
the actual orders.

### About the sign-in — be ready for this question

**This is not real security**, and you should say so plainly:

> "This is a demonstration sign-in, not real security. Everything in a web
> page is sent to the visitor's computer, so anyone could read the PINs in
> the source. A real system checks the password on a server and stores it
> scrambled, so even the people running the server can't read it. What this
> does show properly is *roles* — three jobs, each seeing only the screens
> they need."

That answer will earn you more marks than pretending it's secure.

The login also shows the same message for a wrong username as for a wrong PIN
— deliberate, so it never reveals which usernames exist.

### Demo tip

Sign in as **waiter** and send two or three orders. Sign out, sign in as
**cashier**, and bill one of them. Then sign in as **manager** and show the
revenue. That sequence demonstrates all three roles in about a minute, and it
shows the same order moving through the whole system.
