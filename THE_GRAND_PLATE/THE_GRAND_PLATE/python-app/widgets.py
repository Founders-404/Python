"""
THE GRAND PLATE - Reusable UI Pieces
=====================================
Small building blocks used across the screens, plus three helper functions
that fill gaps CustomTkinter leaves open:

  attach_hover()      - CTkFrame has no hover state of its own
  attach_press()      - CTkButton has hover, but no pressed state
  bind_mousewheel()   - scrolling stops when the cursor sits over a child

All three work by walking a widget and its children and binding events to
every one of them. That is the "recursive binding" idea, and it is the reason
the cards light up and the wheel keeps scrolling no matter where the mouse is.
"""

import customtkinter as ctk
import theme as t


# ---------------------------------------------------------------------------
# Helper 1: walk a widget and all of its children
# ---------------------------------------------------------------------------

def _all_widgets(widget):
    """Yield `widget` and every widget nested inside it, at any depth."""
    yield widget
    for child in widget.winfo_children():
        yield from _all_widgets(child)


def _pointer_inside(widget):
    """True if the mouse pointer is currently within `widget`'s rectangle."""
    try:
        px, py = widget.winfo_pointerxy()
        x, y = widget.winfo_rootx(), widget.winfo_rooty()
        w, h = widget.winfo_width(), widget.winfo_height()
        return x <= px < x + w and y <= py < y + h
    except Exception:
        return False


# ---------------------------------------------------------------------------
# Helper 2: hover state for frames (cards)
# ---------------------------------------------------------------------------

def attach_hover(card, on_enter, on_leave):
    """
    Give a frame a reliable hover state.

    The problem: child labels sit on top of the card and swallow mouse events,
    so a plain <Leave> on the card fires the moment the pointer crosses onto a
    label - making the hover flicker.

    The fix: bind Enter and Leave on the card AND every child. On Leave we
    check whether the pointer is genuinely outside the card before turning the
    hover off.
    """
    def _enter(_event=None):
        on_enter()

    def _leave(_event=None):
        # Let the pointer settle, then confirm it really left the card.
        card.after(1, lambda: (None if _pointer_inside(card) else on_leave()))

    for w in _all_widgets(card):
        w.bind("<Enter>", _enter, add="+")
        w.bind("<Leave>", _leave, add="+")
        try:
            w.configure(cursor="hand2")
        except Exception:
            pass  # some widgets don't accept a cursor option




# ---------------------------------------------------------------------------
# Helper 3: pressed state for buttons
# ---------------------------------------------------------------------------

def attach_press(button, normal_color, pressed_color):
    """
    CustomTkinter buttons support hover_color but have no pressed colour.
    We add one by swapping fg_color on mouse-down and restoring on mouse-up.
    """
    def _down(_event=None):
        button.configure(fg_color=pressed_color)

    def _up(_event=None):
        button.configure(fg_color=normal_color)

    button.bind("<ButtonPress-1>", _down, add="+")
    button.bind("<ButtonRelease-1>", _up, add="+")


# ---------------------------------------------------------------------------
# Helper 4: mouse wheel scrolling over child widgets
# ---------------------------------------------------------------------------

def bind_mousewheel(container, scrollable):
    """
    Bind the mouse wheel on `container` and all its children so scrolling
    keeps working while the cursor is over a card.

    Returning "break" stops the event from also reaching CustomTkinter's own
    global wheel handler - without that, every notch would scroll twice.
    """
    canvas = getattr(scrollable, "_parent_canvas", None)
    if canvas is None:
        return

    def _scroll(event):
        if hasattr(event, "delta") and event.delta:
            steps = -1 * (event.delta // 120)      # Windows / macOS
            if steps == 0:
                steps = -1 if event.delta > 0 else 1
        elif getattr(event, "num", None) == 4:
            steps = -1                              # Linux wheel up
        elif getattr(event, "num", None) == 5:
            steps = 1                               # Linux wheel down
        else:
            return None
        canvas.yview_scroll(int(steps), "units")
        return "break"

    for w in _all_widgets(container):
        w.bind("<MouseWheel>", _scroll, add="+")
        w.bind("<Button-4>", _scroll, add="+")
        w.bind("<Button-5>", _scroll, add="+")


def style_scrollbar(scrollable):
    """Apply the palette to a CTkScrollableFrame's scrollbar."""
    try:
        scrollable._scrollbar.configure(
            fg_color="transparent",
            button_color=t.SCROLL_THUMB,
            button_hover_color=t.SCROLL_THUMB_HOVER,
            width=12,
        )
    except Exception:
        pass


def scroll_to_top(scrollable):
    """Reset a scroll region to the top (used when filters change)."""
    canvas = getattr(scrollable, "_parent_canvas", None)
    if canvas is not None:
        canvas.yview_moveto(0.0)


# ---------------------------------------------------------------------------
# Component: circular letter badge (our category "icon")
# ---------------------------------------------------------------------------

class IconBadge(ctk.CTkFrame):
    """A 28x28 gold-tinted circle with one letter in it."""

    def __init__(self, parent, letter, size=28, **kwargs):
        super().__init__(
            parent, width=size, height=size, corner_radius=size // 2,
            fg_color=t.ACCENT_SUBTLE, **kwargs
        )
        self.pack_propagate(False)
        self.grid_propagate(False)
        ctk.CTkLabel(
            self, text=letter, font=t.f_badge(),
            text_color=t.ACCENT, fg_color="transparent",
        ).place(relx=0.5, rely=0.5, anchor="center")


# ---------------------------------------------------------------------------
# Component: stat card (header dashboard)
# ---------------------------------------------------------------------------

class StatCard(ctk.CTkFrame):
    """
    A small read-only figure shown in the header.

    Deliberately has NO hover state - it isn't clickable, and a hover effect
    on something you can't click misleads the user.
    """

    def __init__(self, parent, label, value, value_color=None, mono=False):
        super().__init__(
            parent, fg_color=t.SURFACE, corner_radius=t.R_MD,
            border_width=t.BORDER_W, border_color=t.BORDER,
        )
        # 3px gold bar down the left edge - our stand-in for a drop shadow,
        # because Tkinter cannot draw shadows.
        accent_bar = ctk.CTkFrame(self, width=3, fg_color=t.ACCENT,
                                  corner_radius=2)
        accent_bar.pack(side="left", fill="y", padx=(0, t.MD),
                        pady=t.SM)

        body = ctk.CTkFrame(self, fg_color="transparent")
        body.pack(side="left", fill="both", expand=True,
                  padx=(0, t.LG), pady=t.MD)

        ctk.CTkLabel(
            body, text=label.upper(), font=t.f_micro(),
            text_color=t.TEXT_MUTED, anchor="w",
        ).pack(anchor="w")

        self.value_label = ctk.CTkLabel(
            body, text=value,
            font=(t.MONO, 16, "bold") if mono else t.f_stat_value(),
            text_color=value_color or t.TEXT, anchor="w",
        )
        self.value_label.pack(anchor="w", pady=(t.XS, 0))

    def set_value(self, value):
        """Update the number shown. Called whenever the cart changes."""
        self.value_label.configure(text=value)


# ---------------------------------------------------------------------------
# Component: category filter pill
# ---------------------------------------------------------------------------

class CategoryPill(ctk.CTkButton):
    """A rounded filter button. Exactly one is active at a time."""

    def __init__(self, parent, text, command):
        super().__init__(
            parent, text=text, command=command,
            font=t.f_button(), height=32, corner_radius=t.R_PILL,
            border_width=t.BORDER_W, border_spacing=0,
            fg_color=t.SURFACE, hover_color=t.SURFACE_RAISED,
            border_color=t.BORDER, text_color=t.TEXT_SECONDARY,
        )
        self.active = False

    def set_active(self, active):
        self.active = active
        if active:
            self.configure(
                fg_color=t.ACCENT, hover_color=t.ACCENT_HOVER,
                border_color=t.ACCENT, text_color=t.BG,
            )
        else:
            self.configure(
                fg_color=t.SURFACE, hover_color=t.SURFACE_RAISED,
                border_color=t.BORDER, text_color=t.TEXT_SECONDARY,
            )


# ---------------------------------------------------------------------------
# Component: food card
# ---------------------------------------------------------------------------

class FoodCard(ctk.CTkFrame):
    """
    One dish, shown as a card.

    Layout, top to bottom:
        badge + dish name + veg dot
        one-line description
        (flexible gap)
        price  ................  [ + Add ] button
    """

    def __init__(self, parent, item, on_add):
        super().__init__(
            parent, width=t.CARD_W, height=t.CARD_H,
            fg_color=t.SURFACE, corner_radius=t.R_MD,
            border_width=t.BORDER_W, border_color=t.BORDER,
        )
        self.grid_propagate(False)
        self.pack_propagate(False)

        self.item = item
        self.on_add = on_add
        self._revert_job = None

        inner = ctk.CTkFrame(self, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=t.LG, pady=t.LG)

        # --- top row: badge, name, veg dot ---
        top = ctk.CTkFrame(inner, fg_color="transparent")
        top.pack(fill="x")

        IconBadge(top, item["badge"]).pack(side="left", padx=(0, t.MD))

        name_box = ctk.CTkFrame(top, fg_color="transparent")
        name_box.pack(side="left", fill="x", expand=True)

        ctk.CTkLabel(
            name_box, text=self._shorten(item["name"], 22),
            font=t.f_h3(), text_color=t.TEXT, anchor="w",
        ).pack(anchor="w")

        ctk.CTkLabel(
            name_box, text=item["category"].upper(),
            font=t.f_micro(), text_color=t.TEXT_MUTED, anchor="w",
        ).pack(anchor="w")

        # Veg / non-veg indicator reuses the semantic palette - no new colours.
        ctk.CTkLabel(
            top, text=t.ICON_DOT, font=(t.UI, 12),
            text_color=t.SUCCESS if item["veg"] else t.ERROR,
        ).pack(side="right", anchor="n")

        # --- description ---
        ctk.CTkLabel(
            inner, text=self._shorten(item["desc"], 32),
            font=t.f_small(), text_color=t.TEXT_SECONDARY,
            anchor="w", justify="left",
        ).pack(anchor="w", pady=(t.MD, 0))

        # --- flexible spacer pushes the price row to the bottom ---
        ctk.CTkFrame(inner, fg_color="transparent", height=1).pack(
            fill="both", expand=True)

        # --- bottom row: price + add button ---
        bottom = ctk.CTkFrame(inner, fg_color="transparent")
        bottom.pack(fill="x")

        ctk.CTkLabel(
            bottom, text=t.money(item["price"]),
            font=t.f_price(), text_color=t.ACCENT,
        ).pack(side="left")

        self.add_btn = ctk.CTkButton(
            bottom, text=f"{t.ICON_PLUS} Add", width=84, height=30,
            corner_radius=t.R_SM, font=t.f_button(),
            fg_color=t.ACCENT, hover_color=t.ACCENT_HOVER,
            text_color=t.BG, command=self._handle_add,
        )
        self.add_btn.pack(side="right")
        attach_press(self.add_btn, t.ACCENT, t.ACCENT_PRESSED)

        # --- interaction states ---
        attach_hover(self, self._hover_on, self._hover_off)

    # -- helpers --
    @staticmethod
    def _shorten(text, limit):
        """Trim long text and finish it with a single-character ellipsis."""
        return text if len(text) <= limit else text[: limit - 1] + "\u2026"

    def _hover_on(self):
        self.configure(fg_color=t.SURFACE_RAISED, border_color=t.ACCENT)

    def _hover_off(self):
        self.configure(fg_color=t.SURFACE, border_color=t.BORDER)

    def _handle_add(self):
        """Confirm the click straight away, right where the user clicked."""
        self.on_add(self.item)

        self.add_btn.configure(text=f"{t.ICON_CHECK} Added")
        if self._revert_job is not None:
            self.after_cancel(self._revert_job)
        self._revert_job = self.after(t.ADDED_LABEL_MS, self._revert_label)

    def _revert_label(self):
        self._revert_job = None
        try:
            self.add_btn.configure(text=f"{t.ICON_PLUS} Add")
        except Exception:
            pass  # card was destroyed by a filter change


# ---------------------------------------------------------------------------
# Component: cart row
# ---------------------------------------------------------------------------

class CartRow(ctk.CTkFrame):
    """
    One line in the order panel.

        Dish name                          [x]
        Rs 260 each          [-] 2 [+]   Rs 520
    """

    def __init__(self, parent, row, on_increase, on_decrease, on_remove):
        super().__init__(parent, fg_color=t.SURFACE_RAISED,
                         corner_radius=t.R_MD)
        self.row = row

        inner = ctk.CTkFrame(self, fg_color="transparent")
        inner.pack(fill="x", padx=t.MD, pady=t.MD)

        # --- top: name + remove ---
        top = ctk.CTkFrame(inner, fg_color="transparent")
        top.pack(fill="x")

        ctk.CTkLabel(top, text=row["name"][:22], font=(t.UI, 13, "bold"),
                     text_color=t.TEXT, anchor="w").pack(side="left")

        remove_btn = ctk.CTkButton(
            top, text=t.ICON_CROSS, width=26, height=26,
            corner_radius=t.R_SM, font=(t.UI, 12, "bold"),
            fg_color="transparent", hover_color=t.ERROR_BG,
            text_color=t.TEXT_MUTED,
            command=lambda: on_remove(row["id"]))
        remove_btn.pack(side="right")

        # --- bottom: unit price, stepper, line total ---
        bottom = ctk.CTkFrame(inner, fg_color="transparent")
        bottom.pack(fill="x", pady=(t.SM, 0))

        ctk.CTkLabel(bottom, text=f"{t.money(row['price'])} each",
                     font=t.f_small(),
                     text_color=t.TEXT_SECONDARY).pack(side="left")

        line_total = row["price"] * row["quantity"]
        ctk.CTkLabel(bottom, text=t.money(line_total),
                     font=(t.UI, 13, "bold"),
                     text_color=t.ACCENT).pack(side="right")

        stepper = ctk.CTkFrame(bottom, fg_color="transparent")
        stepper.pack(side="right", padx=(0, t.MD))

        minus = self._step_button(stepper, t.ICON_MINUS,
                                  lambda: on_decrease(row["id"]))
        minus.pack(side="left")

        ctk.CTkLabel(stepper, text=str(row["quantity"]),
                     font=(t.UI, 13, "bold"), text_color=t.TEXT,
                     width=28).pack(side="left")

        plus = self._step_button(stepper, t.ICON_PLUS,
                                 lambda: on_increase(row["id"]))
        plus.pack(side="left")

        attach_hover(self, self._hover_on, self._hover_off)

    def _step_button(self, parent, glyph, command):
        btn = ctk.CTkButton(
            parent, text=glyph, width=28, height=28, corner_radius=t.R_SM,
            font=(t.UI, 13, "bold"), fg_color=t.SURFACE,
            hover_color=t.ACCENT_SUBTLE, text_color=t.TEXT, command=command)
        attach_press(btn, t.SURFACE, t.ACCENT)
        return btn

    def _hover_on(self):
        self.configure(fg_color=t.CART_ROW_HOVER)

    def _hover_off(self):
        self.configure(fg_color=t.SURFACE_RAISED)


# ---------------------------------------------------------------------------
# Component: empty state
# ---------------------------------------------------------------------------

class EmptyState(ctk.CTkFrame):
    """Shown instead of a blank area when there is nothing to display."""

    def __init__(self, parent, glyph, headline, subtext,
                 action_text=None, action_command=None):
        super().__init__(parent, fg_color="transparent")

        ctk.CTkLabel(self, text=glyph, font=t.f_glyph_lg(),
                     text_color=t.TEXT_MUTED).pack(pady=(t.XXXL, t.LG))

        ctk.CTkLabel(self, text=headline, font=t.f_h3(),
                     text_color=t.TEXT_SECONDARY).pack()

        ctk.CTkLabel(self, text=subtext, font=t.f_small(),
                     text_color=t.TEXT_MUTED).pack(pady=(t.SM, 0))

        # An empty state should always offer a way out of itself.
        if action_text and action_command:
            btn = ctk.CTkButton(
                self, text=action_text, command=action_command,
                width=140, height=36, corner_radius=t.R_SM,
                font=t.f_button(), fg_color="transparent",
                hover_color=t.SURFACE_RAISED, border_width=t.BORDER_W,
                border_color=t.BORDER_STRONG, text_color=t.TEXT,
            )
            btn.pack(pady=(t.XL, t.XXXL))
            attach_press(btn, "transparent", t.SURFACE)
        else:
            ctk.CTkFrame(self, fg_color="transparent", height=t.XXXL).pack()


# ---------------------------------------------------------------------------
# Component: inline banner (success / warning / error)
# ---------------------------------------------------------------------------

class Banner(ctk.CTkFrame):
    """
    A strip of feedback shown inline in the layout.

    We never use tkinter.messagebox - it draws an OS-default grey dialog that
    would break the look of the whole application in one click.
    """

    STYLES = {
        "success": (t.SUCCESS_BG, t.SUCCESS, t.ICON_CHECK),
        "warning": (t.WARNING_BG, t.WARNING, t.ICON_WARN),
        "error":   (t.ERROR_BG, t.ERROR, t.ICON_WARN),
    }

    def __init__(self, parent, message, kind="success"):
        bg, fg, glyph = self.STYLES.get(kind, self.STYLES["success"])
        super().__init__(parent, fg_color=bg, corner_radius=t.R_SM)

        ctk.CTkFrame(self, width=3, fg_color=fg, corner_radius=2).pack(
            side="left", fill="y", padx=(0, t.MD), pady=t.SM)

        ctk.CTkLabel(self, text=glyph, font=(t.UI, 12),
                     text_color=fg).pack(side="left", padx=(0, t.SM))

        ctk.CTkLabel(self, text=message, font=(t.UI, 12),
                     text_color=fg, anchor="w", justify="left").pack(
            side="left", fill="x", expand=True, padx=(0, t.MD), pady=t.SM)
