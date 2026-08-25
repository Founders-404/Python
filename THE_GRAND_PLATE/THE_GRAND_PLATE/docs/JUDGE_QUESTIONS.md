# JUDGE QUESTIONS & ANSWERS

26 questions judges are likely to ask, with answers you can say in your own
words. Read them until the ideas feel natural — don't memorise them word for
word, or it will sound recited.

---

## THE CORE QUESTIONS

### 1. Why did you choose Python?

Three reasons. It's readable — someone who doesn't code can follow a Python
program and roughly understand it, which mattered because I need to explain
every part of this. It has a graphical interface library built in, so I could
make a real desktop app without installing much. And it's what I'm learning, so
I could actually write and fix everything myself rather than copying code I
didn't understand.

### 2. Why did you choose CustomTkinter?

Python's standard interface library is Tkinter, but it looks very dated — grey
boxes and square buttons. CustomTkinter is built on top of Tkinter and adds
modern styling: rounded corners, dark themes, proper hover effects.

I chose it because I wanted this to look like real software, but it's still
just one small install with `pip install customtkinter`, and it works offline.
Something like a web framework would have looked good too, but then I'd need a
browser and a server, which is far more complicated than this project needs.

### 3. Why did you choose this project?

I noticed it in small restaurants near where I live. When they get busy, the
person at the counter is writing bills by hand and doing the GST in their head.
It's slow, mistakes happen, and once the customer walks off with the only copy
there's no record of the sale.

Proper billing software exists but it's expensive and usually needs internet. I
wanted to build something genuinely useful that a small place could actually
run on an ordinary laptop for free.

### 4. How is the bill calculated?

Four steps.

First, each item's total is its **price × quantity** — so two naans at ₹60 is
₹120.

Second, the **subtotal** is all those item totals added together.

Third, **GST is 5% of the subtotal** — subtotal × 0.05.

Fourth, the **grand total is the subtotal plus the GST**.

The important thing is the cashier never types any of these in. They're all
recalculated automatically every time the cart changes, so the bill can't be
wrong.

### 5. How is GST calculated?

GST is exactly 5% of the subtotal — I multiply the subtotal by 0.05 and round
to two decimal places, because money only goes down to paise.

So on a ₹700 order, the GST is ₹35, and the grand total is ₹735.

I applied it to the subtotal rather than to each item separately, which is how
restaurant bills normally work, and it means there's only one place the GST is
ever calculated.

### 6. How does the cart work?

The cart is a **dictionary**. The key is the dish's id number, and the value
holds that dish's details plus how many were ordered.

I used a dictionary rather than a list on purpose. If someone adds Paneer Tikka
when it's already in the cart, I need to find that existing entry and add one
to it. With a dictionary that's an instant, direct lookup — with a list I'd
have to search through every item to find it.

Then plus and minus change the quantity. And if minus is pressed when the
quantity is one, the whole row is removed, because a line showing "0" would
make no sense.

### 7. How does search work?

It goes through every dish in the menu and keeps the ones where what I typed
appears anywhere in the dish's name. I convert both to lowercase first, so
capital letters don't matter.

Because it matches any part of the name rather than just the start, typing
"pan" finds Paneer Tikka and Paneer Butter Masala. And it runs on every
keystroke, so the menu filters as you type — there's no search button to press.

### 8. How does category filtering work?

Each dish stores which category it belongs to. When you click a category
button, the program keeps only the dishes whose category matches the one you
clicked. "All" skips that check and keeps everything.

The nice part is that search and category are checked **in the same function,
at the same time**. So searching "paneer" while "Starters" is selected gives
just Paneer Tikka. I didn't need to write separate code for combining them —
they combine naturally because both conditions have to be true.

### 9. How is the receipt generated?

When Generate Bill is pressed, the program takes a **snapshot** — a frozen copy
— of the cart and the totals at that exact moment, along with the bill number,
the date and time, and the customer's details.

That snapshot gets turned into receipt text: the restaurant heading, the bill
details, then each item lined up in columns, then the subtotal, GST and grand
total.

The snapshot matters. The cart gets emptied for the next customer, but the
receipt already has its own frozen copy — so it can never change afterwards.

### 10. Where is the receipt stored?

In a folder called `receipts` inside the project folder, as a plain text file.

The filename is the bill number, then the date and time — something like
`GP-1004_20260824-1542.txt`. Bill number first so files sort in order, and the
date and time included so two receipts can never overwrite each other.

If the folder doesn't exist, the program creates it automatically the first
time you save.

### 11. Why didn't you use a database?

Mainly because this project doesn't need one. The cart only has to exist while
one customer is being served, and Python's own dictionaries handle that
perfectly. Adding a database would have meant more setup and more code with no
real benefit.

For the permanent record, the saved receipt files do the job — and they have an
advantage: anyone can open and print them without special software.

I did solve one problem a database would normally handle. Bill numbers need to
keep counting up even after the app is closed and reopened. So on startup the
program **counts how many receipt files already exist** and carries on from
there. The saved files are the record.

If I extended this to do sales reports across weeks and months, that's when I'd
add SQLite.

### 12. What Python concepts does this project demonstrate?

- **Lists and dictionaries** — the menu is a list of dictionaries, the cart is a
  dictionary
- **Functions** — the billing maths and the filtering
- **Classes and objects** — the Cart class, and each screen is a class
- **Loops and conditions** — going through the menu, checking what matches
- **String formatting** — laying out the receipt in neat columns
- **File handling** — writing receipts and reading the folder
- **Error handling** — try/except so a failed save doesn't crash the app
- **Event handling** — code that runs when a button is clicked or a key pressed
- **Modules** — splitting the program into files by what each one does

### 13. What are the current limitations?

I'd say the main ones are:

The menu can't be edited inside the app — you have to change the code. There
are no sales reports, so it can't total up a day's takings. It doesn't print
directly; you open the saved file and print from there. The GST rate is fixed
at 5% for everything. There are no discounts or table numbers. And it's one
computer only — you couldn't run two counters at once.

I'd rather be honest about those than pretend it does everything.

### 14. What would you add in the future?

Top of my list would be an **admin screen** so the restaurant could add dishes
and change prices without touching code — that's the thing stopping it being
genuinely usable today.

After that, a **database** to store all past orders, and **sales reports**
showing daily takings and best-selling dishes. Then **proper PDF receipts and
direct printing**, and **discounts**.

Longer term, table numbers, different GST rates per category, and recognising
regular customers by their phone number.

---

## DESIGN & UI/UX QUESTIONS

### 15. Why did you choose a dark theme?

Three reasons. Real point-of-sale systems in restaurants are usually dark,
because staff look at them all day and a bright white screen is tiring.

It also projects better — a bright screen washes out badly on a projector,
while dark backgrounds with light text stay readable.

And practically, it makes the gold accent colour stand out much more, so the
prices and the grand total catch your eye immediately.

### 16. How did you decide the colours and spacing?

I planned the whole design before writing any interface code — I wrote a
specification listing every colour with its exact code, the font sizes, and the
spacing values.

All the spacing is a multiple of 4 pixels, so nothing is randomly spaced. And
every colour lives in one file called `theme.py` — there isn't a single colour
code written anywhere else in the program. That's why it looks consistent: it
would take real effort to make it inconsistent.

### 17. Why don't you use pop-up message boxes for errors?

Because Python's built-in message box uses the operating system's own grey
dialog, and it would look completely wrong against this design — it'd break the
look in one click.

Instead, errors appear inline: right under the field that has the problem, in
the same styling as the rest of the app. I think it's actually clearer too,
because the message is next to the thing that's wrong rather than floating in
the middle of the screen.

### 18. Why are there no icons or images for the food?

That was a deliberate technical decision. I originally wanted food emoji on the
cards, but I found that the version of Tkinter Python uses can't reliably
display most emoji — characters above a certain range show up as blank boxes on
some computers.

I didn't want the app to look broken on an unfamiliar laptop at an exhibition.
So instead each dish shows a small circular badge with its category letter, and
all the symbols I use are ones that display reliably everywhere. It's safer and
it stays consistent.

### 19. How did you make sure it looks good on a projector?

I set the window to 1280 by 800, which fits any laptop and scales cleanly to
what most projectors run.

I also set a minimum font size — nothing on screen is smaller than 10 point,
and anything that small is only labels, never information you'd need to read
from across the room. And the dark background with light text stays readable
when a projector washes the colours out.

### 20. What happens if the user does something unexpected?

I tried to handle the awkward cases. You can't check out with an empty cart —
the button is greyed out. Pressing minus at quantity one removes the item
rather than showing zero. Clear Order asks for confirmation first, because it
can't be undone. Invalid names and phone numbers are caught before the bill is
made. And if saving fails for any reason, you get a calm message rather than
the app closing.

---

## TECHNICAL QUESTIONS

### 21. How is your code organised?

In three layers. The **data layer** is just the menu. The **logic layer** does
all the thinking — cart, billing, receipts. The **interface layer** is what you
see.

The key rule is that information only flows one way: the interface asks the
logic for answers, and the logic reads the data. The logic layer doesn't know
the screen exists at all — it only works with numbers and text.

That's not just tidiness. It's why I could test all the calculations
automatically without ever opening the window.

### 22. How did you test it?

Because the maths is separated from the interface, I could write automated
tests for it. I ran over sixty test cases covering things like adding an item
already in the cart, pressing minus at quantity one, GST on amounts from zero
up to nearly a million rupees, rejecting invalid phone numbers, and checking
the receipt totals exactly match the order panel.

I also tested what happens when saving fails — I deliberately gave it a broken
file path to make sure it shows a message instead of crashing. That actually
found a real bug, which I then fixed.

The interface itself I tested by hand, by using it.

### 23. Did you find any bugs while building it?

Yes, a few. Two are worth mentioning.

The interesting one was in saving receipts. I was catching file errors, but I
found a certain kind of invalid path raises a *different* type of error that
my code wasn't catching — so the app would have closed instead of showing a
message. I fixed it to catch both.

The other was visual. I'd made the food cards slightly too wide, and I worked
out that at the smallest allowed window size the third column would get cut
off. I checked the arithmetic, made the cards narrower and raised the minimum
window size.

### 24. What was the hardest part?

Two things.

Getting the hover effects to work properly. In Tkinter, when you put labels
inside a card, the labels sit on top and swallow the mouse events — so the
card's hover would flicker on and off as you moved across it. I had to write a
helper that attaches the hover to the card *and* everything inside it, and
checks whether the mouse has genuinely left the card before switching it off.
The same problem affected scrolling with the mouse wheel.

The other was making sure the receipt can never disagree with the order. I
solved that with the snapshot — freezing a copy of the cart when the bill is
generated, so clearing the cart afterwards can't affect it.

### 25. Why did you split it into so many files?

Each file has one job, so when something's wrong I know where to look. If a
price is wrong, that's `menu_data.py`. If the GST is wrong, that's
`billing.py`. If a colour looks off, that's `theme.py`.

I deliberately kept it to a reasonable number though. I could have split it
further, but then it'd be harder to follow — and I need to be able to explain
every file.

### 26. Could a real restaurant actually use this?

Not quite as it is — the blocker is that the menu can't be edited without
changing the code, and no restaurant owner is going to do that. That's why it's
first on my improvements list.

But the billing itself is genuinely solid. The calculations are correct and
tested, the receipts are proper records, and the numbering survives restarts.
With an admin screen for the menu, I think a small café could actually run on
this.

---

## IF YOU'RE ASKED SOMETHING YOU DON'T KNOW

Don't guess or freeze. Any of these is a good answer:

> "That's not in this version, but it's something I'd add — let me note it
> down."

> "I'm not certain off the top of my head. Can I show you the part of the code
> that handles it?"

> "That's a good point, I hadn't thought about that."

Judges respect honesty far more than a made-up answer. And "I hadn't thought of
that" often leads to the best conversation of the day.
