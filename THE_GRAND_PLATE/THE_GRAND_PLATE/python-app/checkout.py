"""
THE GRAND PLATE - Checkout Screen
==================================
Collects the customer's name and phone number, shows the order one last
time, and generates the bill.

Validation happens when "Generate Bill" is pressed. If something is wrong,
the message appears under that field - never in a pop-up box.
"""

import customtkinter as ctk

import theme as t
import billing
import receipt as receipt_module
import validation
import widgets as w


class Checkout(ctk.CTkFrame):

    def __init__(self, parent, app):
        super().__init__(parent, fg_color="transparent")
        self.app = app
        self.cart = app.cart

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        card = ctk.CTkFrame(self, fg_color=t.SURFACE, corner_radius=t.R_LG,
                            border_width=t.BORDER_W, border_color=t.BORDER,
                            width=760)
        card.grid(row=0, column=0)
        card.grid_propagate(False)
        card.configure(height=620)

        body = ctk.CTkFrame(card, fg_color="transparent")
        body.pack(fill="both", expand=True, padx=t.XXL, pady=t.XXL)

        # ---- title ----
        ctk.CTkLabel(body, text="Checkout", font=t.f_h1(),
                     text_color=t.TEXT).pack(anchor="w")
        ctk.CTkLabel(body, text="Enter customer details to generate the bill",
                     font=t.f_small(),
                     text_color=t.TEXT_SECONDARY).pack(anchor="w",
                                                       pady=(t.XS, t.XL))

        # ---- two columns: form | summary ----
        columns = ctk.CTkFrame(body, fg_color="transparent")
        columns.pack(fill="both", expand=True)
        columns.grid_columnconfigure(0, weight=1)
        columns.grid_columnconfigure(1, weight=1)
        columns.grid_rowconfigure(0, weight=1)

        self._build_form(columns)
        self._build_summary(columns)

        # ---- actions ----
        actions = ctk.CTkFrame(body, fg_color="transparent")
        actions.pack(fill="x", pady=(t.XL, 0))

        back = ctk.CTkButton(
            actions, text=f"{t.ICON_BACK}  Back to Menu", height=44, width=180,
            corner_radius=t.R_SM, font=t.f_button(), fg_color="transparent",
            hover_color=t.SURFACE_RAISED, border_width=t.BORDER_W,
            border_color=t.BORDER_STRONG, text_color=t.TEXT,
            command=lambda: app.show_screen("dashboard"))
        back.pack(side="left")
        w.attach_press(back, "transparent", t.SURFACE)

        generate = ctk.CTkButton(
            actions, text="Generate Bill", height=44, width=220,
            corner_radius=t.R_SM, font=t.f_button(), fg_color=t.ACCENT,
            hover_color=t.ACCENT_HOVER, text_color=t.BG,
            command=self._generate_bill)
        generate.pack(side="right")
        w.attach_press(generate, t.ACCENT, t.ACCENT_PRESSED)

    # ------------------------------------------------------------------
    def _build_form(self, parent):
        form = ctk.CTkFrame(parent, fg_color="transparent")
        form.grid(row=0, column=0, sticky="nsew", padx=(0, t.XL))

        ctk.CTkLabel(form, text="CUSTOMER DETAILS", font=t.f_micro(),
                     text_color=t.TEXT_MUTED).pack(anchor="w",
                                                   pady=(0, t.MD))

        self.name_entry, self.name_error = self._field(form, "Name")
        self.phone_entry, self.phone_error = self._field(form, "Phone Number")

        self.name_entry.focus_set()

    def _field(self, parent, label):
        ctk.CTkLabel(parent, text=label, font=t.f_body(),
                     text_color=t.TEXT_SECONDARY).pack(anchor="w",
                                                       pady=(t.MD, t.XS))

        entry = ctk.CTkEntry(
            parent, height=42, corner_radius=t.R_SM, font=t.f_body(),
            fg_color=t.SURFACE_RAISED, border_width=t.BORDER_W,
            border_color=t.BORDER, text_color=t.TEXT,
            placeholder_text_color=t.TEXT_MUTED)
        entry.pack(fill="x")

        error = ctk.CTkLabel(parent, text="", font=t.f_small(),
                             text_color=t.ERROR, anchor="w")
        error.pack(anchor="w", pady=(t.XS, 0))

        entry.bind("<FocusIn>",
                   lambda _e: entry.configure(border_color=t.ACCENT))
        entry.bind("<FocusOut>",
                   lambda _e: entry.configure(border_color=t.BORDER))
        # Typing clears the error, so the form never nags mid-correction.
        entry.bind("<KeyRelease>",
                   lambda _e: self._clear_error(entry, error))
        return entry, error

    def _clear_error(self, entry, error_label):
        if error_label.cget("text"):
            error_label.configure(text="")
            entry.configure(border_color=t.ACCENT, border_width=t.BORDER_W)

    def _show_error(self, entry, error_label, message):
        error_label.configure(text=f"{t.ICON_WARN}  {message}")
        entry.configure(border_color=t.ERROR, border_width=2)

    # ------------------------------------------------------------------
    def _build_summary(self, parent):
        box = ctk.CTkFrame(parent, fg_color=t.SURFACE_SUNKEN,
                           corner_radius=t.R_MD)
        box.grid(row=0, column=1, sticky="nsew")

        inner = ctk.CTkFrame(box, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=t.LG, pady=t.LG)

        ctk.CTkLabel(inner, text="ORDER SUMMARY", font=t.f_micro(),
                     text_color=t.TEXT_MUTED).pack(anchor="w",
                                                   pady=(0, t.MD))

        items = ctk.CTkScrollableFrame(inner, fg_color="transparent",
                                       height=180)
        items.pack(fill="both", expand=True)
        w.style_scrollbar(items)

        for row in self.cart.rows():
            line = ctk.CTkFrame(items, fg_color="transparent")
            line.pack(fill="x", pady=(0, t.SM))
            ctk.CTkLabel(line, text=f"{row['quantity']} x {row['name'][:18]}",
                         font=t.f_small(),
                         text_color=t.TEXT).pack(side="left")
            ctk.CTkLabel(line,
                         text=t.money(row["price"] * row["quantity"]),
                         font=t.f_small(),
                         text_color=t.TEXT_SECONDARY).pack(side="right")

        w.bind_mousewheel(items, items)

        ctk.CTkFrame(inner, height=1, fg_color=t.BORDER).pack(fill="x",
                                                              pady=t.MD)

        totals = billing.calculate_totals(self.cart.subtotal())
        self._summary_row(inner, "Subtotal", t.money(totals["subtotal"]))
        self._summary_row(inner, "GST (5%)", t.money(totals["gst"]))

        ctk.CTkFrame(inner, height=1,
                     fg_color=t.BORDER_STRONG).pack(fill="x", pady=t.MD)

        grand = ctk.CTkFrame(inner, fg_color="transparent")
        grand.pack(fill="x")
        ctk.CTkLabel(grand, text="TOTAL", font=t.f_h2(),
                     text_color=t.TEXT).pack(side="left")
        ctk.CTkLabel(grand, text=t.money(totals["grand_total"]),
                     font=t.f_total(), text_color=t.ACCENT).pack(side="right")

    def _summary_row(self, parent, label, value):
        row = ctk.CTkFrame(parent, fg_color="transparent")
        row.pack(fill="x", pady=(0, t.SM))
        ctk.CTkLabel(row, text=label, font=t.f_body(),
                     text_color=t.TEXT_SECONDARY).pack(side="left")
        ctk.CTkLabel(row, text=value, font=t.f_body(),
                     text_color=t.TEXT).pack(side="right")

    # ------------------------------------------------------------------
    def _generate_bill(self):
        """Check the details, then build the bill and show the receipt."""
        name = self.name_entry.get()
        phone = self.phone_entry.get()

        name_ok, name_message = validation.validate_name(name)
        phone_ok, phone_message = validation.validate_phone(phone)

        if not name_ok:
            self._show_error(self.name_entry, self.name_error, name_message)
        if not phone_ok:
            self._show_error(self.phone_entry, self.phone_error, phone_message)
        if not (name_ok and phone_ok):
            return

        # Freeze the cart contents and totals at this moment.
        totals = billing.calculate_totals(self.cart.subtotal())
        bill = receipt_module.make_bill(
            bill_no=billing.format_bill_number(self.app.bill_number),
            customer_name=name.strip(),
            customer_phone=validation.clean_phone(phone),
            items=self.cart.snapshot(),
            totals=totals)

        self.app.current_bill = bill
        self.app.show_screen("receipt")
