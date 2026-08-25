"""
THE GRAND PLATE - Receipt Screen
=================================
Shows the finished bill as a receipt on light "paper", with buttons to save
it and to start the next order.

The same bill dictionary drives both what you see here and what gets written
to the .txt file, so the two can never disagree.
"""

import customtkinter as ctk

import theme as t
import receipt as receipt_module
import widgets as w


class ReceiptView(ctk.CTkFrame):

    def __init__(self, parent, app):
        super().__init__(parent, fg_color="transparent")
        self.app = app
        self.saved_path = None

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        container = ctk.CTkFrame(self, fg_color="transparent")
        container.grid(row=0, column=0)

        # ---- the "paper" ----
        self.paper = ctk.CTkFrame(container, fg_color=t.PAPER_BG,
                                  corner_radius=t.R_MD, width=520)
        self.paper.pack()

        self.paper_text = ctk.CTkLabel(
            self.paper, text="", font=t.f_mono(), text_color=t.PAPER_TEXT,
            justify="left", anchor="w")
        self.paper_text.pack(padx=t.XXL, pady=t.XXL)

        # ---- save confirmation (stays on screen, no auto-dismiss) ----
        self.status_area = ctk.CTkFrame(container, fg_color="transparent")
        self.status_area.pack(fill="x", pady=(t.LG, 0))
        self.status = None

        # ---- actions, outside the paper so it stays clean ----
        actions = ctk.CTkFrame(container, fg_color="transparent")
        actions.pack(fill="x", pady=(t.LG, 0))

        self.save_btn = ctk.CTkButton(
            actions, text="Save Receipt", height=44, width=200,
            corner_radius=t.R_SM, font=t.f_button(), fg_color=t.ACCENT,
            hover_color=t.ACCENT_HOVER, text_color=t.BG,
            command=self._save)
        self.save_btn.pack(side="left", padx=(0, t.MD))
        w.attach_press(self.save_btn, t.ACCENT, t.ACCENT_PRESSED)

        new_order = ctk.CTkButton(
            actions, text=f"{t.ICON_RESET}  New Order", height=44, width=180,
            corner_radius=t.R_SM, font=t.f_button(), fg_color="transparent",
            hover_color=t.SURFACE_RAISED, border_width=t.BORDER_W,
            border_color=t.BORDER_STRONG, text_color=t.TEXT,
            command=self._new_order)
        new_order.pack(side="left")
        w.attach_press(new_order, "transparent", t.SURFACE)

    # ------------------------------------------------------------------
    def show_bill(self, bill):
        """Fill the paper with this bill. Called each time the screen opens."""
        self.bill = bill
        self.saved_path = None
        self.paper_text.configure(
            text=receipt_module.build_receipt_text(bill))

        self.save_btn.configure(state="normal", text="Save Receipt",
                                fg_color=t.ACCENT, text_color=t.BG)
        self._clear_status()

    # ------------------------------------------------------------------
    def _save(self):
        success, result = receipt_module.save_receipt(self.bill)

        if success:
            self.saved_path = result
            self._set_status(f"Receipt saved as {result}", "success")
            self.save_btn.configure(state="disabled",
                                    text=f"{t.ICON_CHECK}  Saved",
                                    fg_color=t.SURFACE_RAISED,
                                    text_color=t.TEXT_MUTED)
            # The bill number only advances once a receipt actually exists.
            self.app.advance_bill_number()
        else:
            self._set_status(result, "error")

    def _set_status(self, message, kind):
        self._clear_status()
        self.status = w.Banner(self.status_area, message, kind)
        self.status.pack(fill="x")

    def _clear_status(self):
        if self.status is not None:
            self.status.destroy()
            self.status = None

    # ------------------------------------------------------------------
    def _new_order(self):
        """Empty the cart and go back to the menu, ready for the next customer."""
        self.app.start_new_order()
