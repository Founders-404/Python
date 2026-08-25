# EXHIBITION DEMONSTRATION SCRIPT

A script you can follow while presenting. Each step has an action and a line
you can say. The whole demo takes about 3 minutes.

---

## BEFORE THE JUDGES ARRIVE

- [ ] Laptop plugged in and connected to the projector
- [ ] Terminal already open in the project folder
- [ ] Run the app once and close it, so the first launch is not slow
- [ ] Open the `receipts` folder in a File Explorer window and leave it
      minimised, ready to show at the end
- [ ] Save **two or three practice receipts** beforehand — a bill number like
      GP-1004 looks better than GP-1001 and proves numbering works
- [ ] Screen brightness up

---

## STEP 1 — Open the application

**Do:** Type `python main.py` and press Enter.

**Say:**
> "This is The Grand Plate — a billing system for a restaurant. Everything you
> see is built in Python, and it runs completely offline on this laptop."

**Point at the header:**
> "Across the top is the restaurant name, and three live figures — items in the
> cart, the order total, and the next bill number."

---

## STEP 2 — Show the menu

**Do:** Move the mouse slowly over two or three food cards so the judges see
them light up.

**Say:**
> "On the left is the menu — thirteen dishes across four categories. Each card
> shows the dish, its category, and its price."

---

## STEP 3 — Show category filtering

**Do:** Click **Starters**. Pause. Then click **Desserts**. Pause. Then **All**.

**Say:**
> "These buttons filter by category. Behind this, the program checks every
> dish and keeps only the ones in the category I chose."

---

## STEP 4 — Show search

**Do:** Type `pan` slowly in the search box.

**Say:**
> "Search works as I type — it doesn't need a search button. Typing 'pan' finds
> both Paneer dishes because it matches any part of the name."

**Do:** Now click **Starters** while `pan` is still typed.

**Say:**
> "And search and category work together — now it's only showing Paneer
> starters. That's the same single function doing both checks at once."

**Do:** Clear the search with the ✕ and click **All**.

---

## STEP 5 — Show the empty state *(optional, if you have time)*

**Do:** Type `pizza`.

**Say:**
> "If nothing matches, it doesn't just go blank — it explains what happened and
> offers a way back."

**Do:** Click **Clear Filters**.

---

## STEP 6 — Add food to the order

**Do:** Click **Add** on **Paneer Tikka**, then **Paneer Butter Masala**, then
**Butter Naan**.

**Say:**
> "Now I'll build an order the way a cashier would."

**Point at the header while clicking:**
> "Watch the top of the screen — the item count and the total update instantly
> with every click. Nothing is typed in by hand."

---

## STEP 7 — Adjust quantities

**Do:** Click **+** on Butter Naan to make it 2.

**Say:**
> "The customer wants two naans. I press plus, and the line total, the
> subtotal, the GST and the grand total all recalculate immediately."

**Do:** Click **−** once on something, then **+** again to put it back.

**Say:**
> "Minus works the same way. And if I press minus when the quantity is one, the
> item is removed completely — because a line showing zero would make no sense."

---

## STEP 8 — Point out the totals

**Do:** Point at the bottom of the order panel.

**Say:**
> "Here's the breakdown. Subtotal is every item's price times its quantity added
> up. GST is five percent of that subtotal. The grand total is the two added
> together — and it's the biggest thing on the panel, because it's the number
> the customer cares about."

---

## STEP 9 — Go to checkout

**Do:** Click **Proceed to Checkout**.

**Say:**
> "Now the customer's details."

---

## STEP 10 — Show the validation *(this impresses judges — do not skip it)*

**Do:** Leave both fields empty and click **Generate Bill**.

**Say:**
> "If I try to continue without filling anything in, it won't let me — and it
> tells me exactly what's wrong, under the field that has the problem."

**Do:** Type a name, then type `12345` as the phone and click **Generate Bill**.

**Say:**
> "And it checks that the phone number is actually valid — ten digits, starting
> with 6, 7, 8 or 9, like a real Indian mobile number."

**Do:** Correct it to `9876543210`.

**Say:**
> "As soon as I start fixing it, the error disappears. It doesn't keep nagging
> while I'm typing."

---

## STEP 11 — Generate the bill

**Do:** Click **Generate Bill**.

**Say:**
> "And there's the receipt."

---

## STEP 12 — Show the receipt

**Do:** Let the judges read it for a moment. Point at parts as you speak.

**Say:**
> "This is laid out like a real printed bill — the restaurant name, the bill
> number, the date and time, the customer's details, every item with its
> quantity and rate, and then the subtotal, the GST and the grand total.
>
> These figures are the exact same ones from the order panel — the program
> takes a frozen copy of the order at the moment the bill is made, so the
> receipt can never disagree with what was ordered."

---

## STEP 13 — Save the receipt

**Do:** Click **Save Receipt**.

**Say:**
> "Saving writes it to a file on this laptop. The message shows the exact
> filename, and the button changes to 'Saved' so I can't accidentally save the
> same bill twice."

---

## STEP 14 — Show the saved file *(the strongest moment of the demo)*

**Do:** Bring up the File Explorer window showing the `receipts` folder. Open
the newest file in Notepad.

**Say:**
> "Here's the actual file on the computer. The filename has the bill number and
> the date and time, so bills sort in order and two receipts can never
> overwrite each other. This is a permanent record — and it prints straight
> from Notepad."

**Do:** Close Notepad and go back to the app.

---

## STEP 15 — Start a new order

**Do:** Click **New Order**.

**Say:**
> "And that resets everything for the next customer — the cart is empty, the
> totals are back to zero, and the bill number has moved up by one, ready for
> the next bill."

**Point at the header:**
> "You can see the next bill number there has gone up."

---

## IF SOMETHING GOES WRONG

- **The app won't start:** `pip install customtkinter`, then try again.
- **You get lost mid-demo:** click **New Order** and start from Step 6.
- **A judge asks something you don't know:** *"That's not in this version, but
  it's on my list of future improvements"* is a perfectly good answer.
- **Stay calm.** Judges are more impressed by someone who explains their work
  clearly than by someone who never makes a mistake.
