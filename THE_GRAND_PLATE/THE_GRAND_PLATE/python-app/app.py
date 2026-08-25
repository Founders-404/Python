"""
THE GRAND PLATE - Application Shell
====================================
Creates the window, draws the header that stays on every screen, and swaps
whole screens in and out of the content area rather than opening pop-ups.

It also holds the two things every screen needs to share: the cart, and the
current bill number.
"""

from datetime import datetime

import customtkinter as ctk

import theme as t
import billing
import widgets as w
from cart import Cart
from receipt import RECEIPTS_FOLDER
from dashboard import Dashboard
from checkout import Checkout
from receipt_view import ReceiptView


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        # Fonts can only be checked once a Tk root exists, so this runs first.
        t.resolve_fonts()
        ctk.set_appearance_mode("dark")

        self.title("THE GRAND PLATE - Restaurant & Cafe | Billing System")
        self.geometry(f"{t.WINDOW_W}x{t.WINDOW_H}")
        self.minsize(t.MIN_W, t.MIN_H)
        self.configure(fg_color=t.BG)      # set explicitly - no default grey
        self._centre_window()

        # --- shared state ---
        self.cart = Cart()
        self.bill_number = billing.next_bill_number(RECEIPTS_FOLDER)
        self.current_bill = None

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self._build_header()

        self.content = ctk.CTkFrame(self, fg_color="transparent")
        self.content.grid(row=1, column=0, sticky="nsew", padx=t.XL, pady=t.XL)
        self.content.grid_rowconfigure(0, weight=1)
        self.content.grid_columnconfigure(0, weight=1)

        self.screens = {}
        self.show_screen("dashboard")
        self._tick_clock()

    # ------------------------------------------------------------------
    def _centre_window(self):
        self.update_idletasks()
        x = (self.winfo_screenwidth() - t.WINDOW_W) // 2
        y = (self.winfo_screenheight() - t.WINDOW_H) // 3
        self.geometry(f"{t.WINDOW_W}x{t.WINDOW_H}+{max(x, 0)}+{max(y, 0)}")

    # ------------------------------------------------------------------
    def _build_header(self):
        header = ctk.CTkFrame(self, fg_color=t.SURFACE, corner_radius=0,
                              height=t.HEADER_H)
        header.grid(row=0, column=0, sticky="ew")
        header.grid_propagate(False)

        ctk.CTkFrame(header, height=1, fg_color=t.BORDER).pack(side="bottom",
                                                               fill="x")

        # ---- branding ----
        brand = ctk.CTkFrame(header, fg_color="transparent")
        brand.pack(side="left", padx=(t.XL, 0), pady=t.LG)

        # 3px gold rule acts as a logo mark - no image file needed.
        ctk.CTkFrame(brand, width=3, fg_color=t.ACCENT,
                     corner_radius=2).pack(side="left", fill="y",
                                           padx=(0, t.MD))

        text_block = ctk.CTkFrame(brand, fg_color="transparent")
        text_block.pack(side="left")

        wordmark = ctk.CTkFrame(text_block, fg_color="transparent")
        wordmark.pack(anchor="w")

        # Tkinter has no letter-spacing setting, so the wordmark is spaced by
        # putting thin gaps between characters. Used only here and on the
        # tagline - never on body text, where it would hurt readability.
        ctk.CTkLabel(wordmark, text=self._spaced("THE") + " ",
                     font=t.f_wordmark(),
                     text_color=t.TEXT_SECONDARY).pack(side="left")
        ctk.CTkLabel(wordmark, text=self._spaced("GRAND PLATE"),
                     font=t.f_wordmark(),
                     text_color=t.ACCENT).pack(side="left")

        ctk.CTkLabel(text_block, text=self._spaced("Restaurant & Cafe"),
                     font=t.f_tagline(),
                     text_color=t.TEXT_SECONDARY).pack(anchor="w",
                                                       pady=(t.XS, 0))

        # ---- clock ----
        self.clock_label = ctk.CTkLabel(header, text="", font=t.f_small(),
                                        text_color=t.TEXT_SECONDARY)
        self.clock_label.pack(side="right", padx=(t.LG, t.XL))

        # ---- stat cards ----
        stats = ctk.CTkFrame(header, fg_color="transparent")
        stats.pack(side="right", pady=t.LG)

        self.stat_items = w.StatCard(stats, "Items in Cart", "0")
        self.stat_items.pack(side="left", padx=(0, t.LG))

        self.stat_total = w.StatCard(stats, "Order Total", t.money(0),
                                     value_color=t.ACCENT)
        self.stat_total.pack(side="left", padx=(0, t.LG))

        self.stat_bill = w.StatCard(stats, "Next Bill No.", "",
                                    value_color=t.TEXT_SECONDARY, mono=True)
        self.stat_bill.pack(side="left")
        self._refresh_bill_stat()

    @staticmethod
    def _spaced(text):
        """Fake letter-spacing by putting a thin space between characters."""
        return "\u2009".join(text)

    # ------------------------------------------------------------------
    def _tick_clock(self):
        now = datetime.now()
        stamp = (now.strftime("%d %b %Y") + f"  {t.ICON_DIAMOND}  "
                 + now.strftime("%H:%M"))
        self.clock_label.configure(text=stamp)
        self.after(30_000, self._tick_clock)      # refresh every 30 seconds

    # ------------------------------------------------------------------
    def show_screen(self, name):
        """Swap the visible screen. Screens are built once, then reused."""
        if name not in self.screens:
            if name == "dashboard":
                self.screens[name] = Dashboard(self.content, self)
            elif name == "receipt":
                self.screens[name] = ReceiptView(self.content, self)
            else:
                raise ValueError(f"Unknown screen: {name}")

        # Checkout is rebuilt every visit so its order summary is current.
        if name == "checkout":
            if name in self.screens:
                self.screens[name].destroy()
            self.screens[name] = Checkout(self.content, self)

        for screen in self.screens.values():
            screen.grid_forget()

        screen = self.screens[name]
        if name == "receipt" and self.current_bill is not None:
            screen.show_bill(self.current_bill)
        screen.grid(row=0, column=0, sticky="nsew")

    # ------------------------------------------------------------------
    def update_stats(self, item_count, order_total):
        """Called by the dashboard whenever the cart changes."""
        self.stat_items.set_value(str(item_count))
        self.stat_total.set_value(t.money(order_total))

    def _refresh_bill_stat(self):
        self.stat_bill.set_value(billing.format_bill_number(self.bill_number))

    def advance_bill_number(self):
        """Move to the next bill number once a receipt has been saved."""
        self.bill_number += 1
        self._refresh_bill_stat()

    def start_new_order(self):
        """Reset everything for the next customer."""
        self.cart.clear()
        self.current_bill = None
        if "dashboard" in self.screens:
            self.screens["dashboard"].refresh_cart()
        self.show_screen("dashboard")
