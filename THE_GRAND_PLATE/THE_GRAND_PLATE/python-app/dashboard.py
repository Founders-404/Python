"""
THE GRAND PLATE - Dashboard Screen
===================================
The main screen. Two panels side by side:

    left  : menu browsing  - search box, category pills, scrolling card grid
    right : order panel    - the live cart with quantities and totals

Both panels work the same way: when something changes, redraw that panel
from the current data. Menu changes -> refresh_menu(). Cart changes ->
refresh_cart().
"""

import customtkinter as ctk

import theme as t
import menu_data
import billing
import widgets as w


class Dashboard(ctk.CTkFrame):

    def __init__(self, parent, app):
        super().__init__(parent, fg_color="transparent")
        self.app = app
        self.cart = app.cart          # the one shared cart

        self.active_category = menu_data.ALL
        self.search_var = ctk.StringVar()
        self.search_var.trace_add("write", self._on_search_change)

        self.cards = []
        self.empty_state = None
        self.cart_widgets = []
        self.toast = None
        self._toast_job = None
        self._confirm_box = None

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0, minsize=t.ORDER_PANEL_W)
        self.grid_rowconfigure(0, weight=1)

        self._build_menu_panel()
        self._build_order_panel()

        self.refresh_menu()
        self.refresh_cart()

    # ==================================================================
    # LEFT: menu browsing
    # ==================================================================
    def _build_menu_panel(self):
        panel = ctk.CTkFrame(self, fg_color="transparent")
        panel.grid(row=0, column=0, sticky="nsew", padx=(0, t.XL))
        panel.grid_rowconfigure(2, weight=1)
        panel.grid_columnconfigure(0, weight=1)

        search_box = ctk.CTkFrame(
            panel, fg_color=t.SURFACE_RAISED, corner_radius=t.R_SM,
            border_width=t.BORDER_W, border_color=t.BORDER, height=40)
        search_box.grid(row=0, column=0, sticky="ew")
        search_box.pack_propagate(False)

        ctk.CTkLabel(search_box, text=t.ICON_SEARCH, font=(t.UI, 15),
                     text_color=t.TEXT_MUTED).pack(side="left",
                                                   padx=(t.MD, t.SM))

        self.search_entry = ctk.CTkEntry(
            search_box, textvariable=self.search_var,
            placeholder_text="Search dishes by name...",
            font=t.f_body(), fg_color="transparent", border_width=0,
            text_color=t.TEXT, placeholder_text_color=t.TEXT_MUTED)
        self.search_entry.pack(side="left", fill="both", expand=True,
                               padx=(0, t.SM), pady=t.XS)

        self.search_entry.bind(
            "<FocusIn>", lambda _e: search_box.configure(border_color=t.ACCENT))
        self.search_entry.bind(
            "<FocusOut>", lambda _e: search_box.configure(border_color=t.BORDER))

        self.clear_btn = ctk.CTkButton(
            search_box, text=t.ICON_CROSS, width=32, height=28,
            corner_radius=t.R_SM, font=(t.UI, 13, "bold"),
            fg_color="transparent", hover_color=t.SURFACE,
            text_color=t.TEXT_MUTED, command=self._clear_search)

        pill_row = ctk.CTkFrame(panel, fg_color="transparent")
        pill_row.grid(row=1, column=0, sticky="ew", pady=(t.LG, t.MD))

        self.pills = {}
        for name in [menu_data.ALL] + menu_data.CATEGORIES:
            pill = w.CategoryPill(
                pill_row, name, command=lambda n=name: self._select_category(n))
            pill.pack(side="left", padx=(0, t.SM))
            self.pills[name] = pill
        self.pills[menu_data.ALL].set_active(True)

        self.result_label = ctk.CTkLabel(pill_row, text="", font=t.f_small(),
                                         text_color=t.TEXT_MUTED)
        self.result_label.pack(side="right", padx=(0, t.XS))

        self.grid_area = ctk.CTkScrollableFrame(
            panel, fg_color=t.SURFACE_SUNKEN, corner_radius=t.R_MD)
        self.grid_area.grid(row=2, column=0, sticky="nsew")
        w.style_scrollbar(self.grid_area)

        for col in range(t.GRID_COLUMNS):
            self.grid_area.grid_columnconfigure(col, weight=0)
        self.grid_area.grid_columnconfigure(t.GRID_COLUMNS, weight=1)

    # ==================================================================
    # RIGHT: order panel
    # ==================================================================
    def _build_order_panel(self):
        panel = ctk.CTkFrame(
            self, fg_color=t.SURFACE, corner_radius=t.R_LG,
            border_width=t.BORDER_W, border_color=t.BORDER,
            width=t.ORDER_PANEL_W)
        panel.grid(row=0, column=1, sticky="nsew")
        panel.grid_propagate(False)

        head = ctk.CTkFrame(panel, fg_color="transparent")
        head.pack(fill="x", padx=t.XL, pady=(t.XL, t.MD))

        ctk.CTkLabel(head, text="Current Order", font=t.f_h2(),
                     text_color=t.TEXT).pack(side="left")

        count_pill = ctk.CTkFrame(head, fg_color=t.ACCENT_SUBTLE,
                                  corner_radius=t.R_PILL, height=24, width=34)
        count_pill.pack(side="right")
        count_pill.pack_propagate(False)
        self.count_label = ctk.CTkLabel(count_pill, text="0", font=t.f_badge(),
                                        text_color=t.ACCENT)
        self.count_label.place(relx=0.5, rely=0.5, anchor="center")

        self.toast_area = ctk.CTkFrame(panel, fg_color="transparent")
        self.toast_area.pack(fill="x", padx=t.XL)

        self.cart_area = ctk.CTkScrollableFrame(panel, fg_color="transparent")
        self.cart_area.pack(fill="both", expand=True, padx=t.LG)
        self.cart_area.grid_columnconfigure(0, weight=1)
        w.style_scrollbar(self.cart_area)

        # Totals pinned to the bottom so the grand total never scrolls away.
        totals = ctk.CTkFrame(panel, fg_color="transparent")
        totals.pack(fill="x", side="bottom", padx=t.XL, pady=(t.MD, t.XL))

        self.subtotal_label = self._total_row(totals, "Subtotal")
        self.gst_label = self._total_row(totals, "GST (5%)")

        ctk.CTkFrame(totals, height=1, fg_color=t.BORDER_STRONG).pack(
            fill="x", pady=t.MD)

        grand = ctk.CTkFrame(totals, fg_color="transparent")
        grand.pack(fill="x")
        ctk.CTkLabel(grand, text="TOTAL", font=t.f_h2(),
                     text_color=t.TEXT).pack(side="left")
        self.grand_label = ctk.CTkLabel(grand, text=t.money(0),
                                        font=t.f_total(), text_color=t.ACCENT)
        self.grand_label.pack(side="right")

        self.checkout_btn = ctk.CTkButton(
            totals, text="Proceed to Checkout", height=44,
            corner_radius=t.R_SM, font=t.f_button(),
            fg_color=t.ACCENT, hover_color=t.ACCENT_HOVER,
            text_color=t.BG, command=self._go_to_checkout)
        self.checkout_btn.pack(fill="x", pady=(t.XL, t.SM))
        w.attach_press(self.checkout_btn, t.ACCENT, t.ACCENT_PRESSED)

        self.clear_order_btn = ctk.CTkButton(
            totals, text="Clear Order", height=36, corner_radius=t.R_SM,
            font=t.f_button(), fg_color="transparent",
            hover_color=t.ERROR_BG, border_width=t.BORDER_W,
            border_color=t.BORDER_STRONG, text_color=t.TEXT_SECONDARY,
            command=self._ask_clear_order)
        self.clear_order_btn.pack(fill="x")

    def _total_row(self, parent, label):
        row = ctk.CTkFrame(parent, fg_color="transparent")
        row.pack(fill="x", pady=(0, t.MD))
        ctk.CTkLabel(row, text=label, font=t.f_body(),
                     text_color=t.TEXT_SECONDARY).pack(side="left")
        value = ctk.CTkLabel(row, text=t.money(0), font=t.f_body(),
                             text_color=t.TEXT)
        value.pack(side="right")
        return value

    # ==================================================================
    # Menu filtering
    # ==================================================================
    def _select_category(self, name):
        self.active_category = name
        for pill_name, pill in self.pills.items():
            pill.set_active(pill_name == name)
        self.refresh_menu()

    def _on_search_change(self, *_args):
        if self.search_var.get().strip():
            self.clear_btn.pack(side="right", padx=(0, t.SM))
        else:
            self.clear_btn.pack_forget()
        self.refresh_menu()

    def _clear_search(self):
        self.search_var.set("")
        self.search_entry.focus_set()

    def _reset_filters(self):
        self.search_var.set("")
        self._select_category(menu_data.ALL)

    def refresh_menu(self):
        """Redraw the card grid for the current search text + category."""
        results = menu_data.filter_menu(self.search_var.get(),
                                        self.active_category)

        for card in self.cards:
            card.destroy()
        self.cards.clear()
        if self.empty_state is not None:
            self.empty_state.destroy()
            self.empty_state = None

        if not results:
            self.result_label.configure(text="")
            self.empty_state = w.EmptyState(
                self.grid_area, t.ICON_SEARCH, "No dishes found",
                "Try a different name or category",
                action_text="Clear Filters", action_command=self._reset_filters)
            self.empty_state.grid(row=0, column=0,
                                  columnspan=t.GRID_COLUMNS + 1,
                                  pady=t.XXL, sticky="n")
            return

        for index, item in enumerate(results):
            row, col = divmod(index, t.GRID_COLUMNS)
            card = w.FoodCard(self.grid_area, item, on_add=self._on_add_item)
            card.grid(row=row, column=col, padx=(0, t.LG), pady=(0, t.LG),
                      sticky="nw")
            self.cards.append(card)

        count = len(results)
        self.result_label.configure(
            text=f"{count} dish{'es' if count != 1 else ''}")

        w.bind_mousewheel(self.grid_area, self.grid_area)
        w.scroll_to_top(self.grid_area)

    # ==================================================================
    # Cart
    # ==================================================================
    def _on_add_item(self, item):
        self.cart.add_item(item)
        self.refresh_cart()
        self._show_toast(f"{item['name']} added to order")

    def refresh_cart(self):
        """Redraw the order panel from the cart's current contents."""
        for widget in self.cart_widgets:
            widget.destroy()
        self.cart_widgets.clear()

        if self.cart.is_empty():
            empty = w.EmptyState(self.cart_area, t.ICON_DIAMOND,
                                 "No items yet",
                                 "Select a dish to start the order")
            empty.grid(row=0, column=0, sticky="ew")
            self.cart_widgets.append(empty)
        else:
            for index, row in enumerate(self.cart.rows()):
                cart_row = w.CartRow(self.cart_area, row,
                                     on_increase=self._on_increase,
                                     on_decrease=self._on_decrease,
                                     on_remove=self._on_remove)
                cart_row.grid(row=index, column=0, sticky="ew", pady=(0, t.SM))
                self.cart_widgets.append(cart_row)

        w.bind_mousewheel(self.cart_area, self.cart_area)
        self._update_totals()

    def _update_totals(self):
        """Recalculate every figure shown, in the panel and in the header."""
        totals = billing.calculate_totals(self.cart.subtotal())

        self.subtotal_label.configure(text=t.money(totals["subtotal"]))
        self.gst_label.configure(text=t.money(totals["gst"]))
        self.grand_label.configure(text=t.money(totals["grand_total"]))
        self.count_label.configure(text=str(self.cart.total_quantity()))

        # Checkout is only offered once something has actually been ordered.
        if self.cart.is_empty():
            self.checkout_btn.configure(state="disabled",
                                        fg_color=t.SURFACE_RAISED,
                                        text_color=t.TEXT_MUTED, hover=False)
            self.clear_order_btn.configure(state="disabled",
                                           text_color=t.TEXT_MUTED)
        else:
            self.checkout_btn.configure(state="normal", fg_color=t.ACCENT,
                                        text_color=t.BG, hover=True)
            self.clear_order_btn.configure(state="normal",
                                           text_color=t.TEXT_SECONDARY)

        self.app.update_stats(self.cart.total_quantity(),
                              totals["grand_total"])

    def _on_increase(self, item_id):
        self.cart.increase(item_id)
        self.refresh_cart()

    def _on_decrease(self, item_id):
        """At quantity 1 this removes the line, so no '0' row is ever shown."""
        self.cart.decrease(item_id)
        self.refresh_cart()

    def _on_remove(self, item_id):
        name = self.cart.items.get(item_id, {}).get("name", "Item")
        self.cart.remove(item_id)
        self.refresh_cart()
        self._show_toast(f"{name} removed", kind="warning")

    # ==================================================================
    # Clear order (asks first)
    # ==================================================================
    def _ask_clear_order(self):
        if self.cart.is_empty():
            return
        self._show_confirm("Clear the whole order?", "Yes, clear",
                           self._do_clear_order)

    def _do_clear_order(self):
        self.cart.clear()
        self.refresh_cart()
        self._show_toast("Order cleared", kind="warning")

    def _show_confirm(self, message, confirm_text, on_confirm):
        """
        An inline confirm strip shown in the panel itself.

        We never use tkinter.messagebox - it draws a grey system dialog that
        would break the look of the whole application.
        """
        self._hide_confirm()

        box = ctk.CTkFrame(self.toast_area, fg_color=t.WARNING_BG,
                           corner_radius=t.R_SM)
        box.pack(fill="x", pady=(0, t.MD))

        ctk.CTkLabel(box, text=f"{t.ICON_WARN}  {message}", font=(t.UI, 12),
                     text_color=t.WARNING).pack(anchor="w", padx=t.MD,
                                                pady=(t.SM, t.XS))

        buttons = ctk.CTkFrame(box, fg_color="transparent")
        buttons.pack(fill="x", padx=t.MD, pady=(0, t.SM))

        def confirm():
            self._hide_confirm()
            on_confirm()

        yes = ctk.CTkButton(buttons, text=confirm_text, height=30, width=100,
                            corner_radius=t.R_SM, font=t.f_button(),
                            fg_color=t.ERROR, hover_color=t.ERROR_HOVER,
                            text_color=t.TEXT, command=confirm)
        yes.pack(side="left", padx=(0, t.SM))
        w.attach_press(yes, t.ERROR, t.ERROR_PRESSED)

        no = ctk.CTkButton(buttons, text="Cancel", height=30, width=80,
                           corner_radius=t.R_SM, font=t.f_button(),
                           fg_color="transparent",
                           hover_color=t.SURFACE_RAISED,
                           border_width=t.BORDER_W,
                           border_color=t.BORDER_STRONG,
                           text_color=t.TEXT, command=self._hide_confirm)
        no.pack(side="left")

        self._confirm_box = box

    def _hide_confirm(self):
        if self._confirm_box is not None:
            self._confirm_box.destroy()
            self._confirm_box = None

    # ==================================================================
    # Checkout
    # ==================================================================
    def _go_to_checkout(self):
        if self.cart.is_empty():
            self._show_toast("Add at least one item before checkout.",
                             kind="warning")
            return
        self._hide_confirm()
        self.app.show_screen("checkout")

    # ==================================================================
    # Toast messages
    # ==================================================================
    def _show_toast(self, message, kind="success"):
        if self.toast is not None:
            self.toast.destroy()
        if self._toast_job is not None:
            self.after_cancel(self._toast_job)
            self._toast_job = None

        self.toast = w.Banner(self.toast_area, message, kind)
        self.toast.pack(fill="x", pady=(0, t.MD))
        self._toast_job = self.after(t.TOAST_MS, self._hide_toast)

    def _hide_toast(self):
        self._toast_job = None
        if self.toast is not None:
            self.toast.destroy()
            self.toast = None
