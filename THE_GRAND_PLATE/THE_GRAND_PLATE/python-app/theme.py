"""
THE GRAND PLATE - Design System
================================
Every colour, font, size and spacing value used anywhere in this application
comes from this one file. No screen file contains a literal hex code.

This is the Phase 2 design specification translated into Python constants.
"""

import tkinter.font as tkfont

# ---------------------------------------------------------------------------
# 1. COLOUR PALETTE  (24 tokens, closed set)
# ---------------------------------------------------------------------------

# --- Core surfaces ---
BG = "#16181D"   # app canvas
SURFACE = "#1E2128"   # cards, panels, header
SURFACE_RAISED = "#262A33"   # hover, input fields, qty buttons
SURFACE_SUNKEN = "#111318"   # behind scrollable card grids
BORDER = "#2E323B"   # default 1px borders
BORDER_STRONG = "#3A3F4A"   # dividers, secondary button outlines

# --- Accent ---
ACCENT = "#E8A33D"   # primary gold
ACCENT_HOVER = "#F2B457"
ACCENT_PRESSED = "#C98A2E"
ACCENT_SUBTLE = "#33281A"   # gold-tinted dark fill

# --- Text ---
TEXT = "#F5F1EA"   # warm off-white (never pure white)
TEXT_SECONDARY = "#9A958D"
TEXT_MUTED = "#6E6A64"

# --- Semantic ---
SUCCESS = "#4CAF7D"
SUCCESS_BG = "#1B3328"
ERROR = "#E5544B"
ERROR_BG = "#3A1F1D"
WARNING = "#F0C24B"
WARNING_BG = "#3A3018"

# --- Receipt "paper" sub-palette (used only on the receipt view) ---
PAPER_BG = "#F7F3EA"
PAPER_TEXT = "#1F1C17"

# --- Derived interaction shades (declared, not ad-hoc) ---
CART_ROW_HOVER = "#2C313B"
SCROLL_THUMB = BORDER_STRONG
SCROLL_THUMB_HOVER = "#4A505C"
ERROR_HOVER = "#EF6A61"
ERROR_PRESSED = "#C4453D"


# ---------------------------------------------------------------------------
# 2. SPACING SCALE  (base unit 4px)
# ---------------------------------------------------------------------------
XS = 4
SM = 8
MD = 12
LG = 16
XL = 24
XXL = 32
XXXL = 48

# --- Corner radii ---
R_SM = 8    # buttons, entries, steppers
R_MD = 12   # cards, cart rows
R_LG = 16   # major panels
R_PILL = 16  # category pills (32px tall -> reads fully rounded)

BORDER_W = 1


# ---------------------------------------------------------------------------
# 3. LAYOUT CONSTANTS
# ---------------------------------------------------------------------------
WINDOW_W = 1280
WINDOW_H = 800
MIN_W = 1200   # 3 card columns + order panel need this much
MIN_H = 700

HEADER_H = 88
ORDER_PANEL_W = 360

CARD_W = 232
CARD_H = 172
GRID_COLUMNS = 3

# Feedback timings (ms) - the only motion allowed by the spec
TOAST_MS = 1800
ADDED_LABEL_MS = 900


# ---------------------------------------------------------------------------
# 4. TYPOGRAPHY
# ---------------------------------------------------------------------------
# Tkinter can only use fonts installed on the machine, so each role has a
# fallback chain. resolve_fonts() picks the first one that actually exists.

_DISPLAY_CHAIN = ["Georgia", "Palatino Linotype", "Times New Roman"]
_UI_CHAIN = ["Segoe UI", "Helvetica Neue", "Helvetica", "Arial"]
_MONO_CHAIN = ["Consolas", "Menlo", "DejaVu Sans Mono", "Courier New"]

# Filled in by resolve_fonts() once a Tk root exists.
DISPLAY = "Times New Roman"
UI = "Arial"
MONO = "Courier New"


def _first_available(chain, fallback):
    """Return the first font family in `chain` installed on this machine."""
    try:
        installed = {f.lower() for f in tkfont.families()}
    except Exception:
        return fallback
    for family in chain:
        if family.lower() in installed:
            return family
    return fallback


def resolve_fonts():
    """Pick real font families. Must be called AFTER the Tk root is created."""
    global DISPLAY, UI, MONO
    DISPLAY = _first_available(_DISPLAY_CHAIN, "Times New Roman")
    UI = _first_available(_UI_CHAIN, "Arial")
    MONO = _first_available(_MONO_CHAIN, "Courier New")


# --- Type scale --------------------------------------------------------------
# Returned as (family, size, weight) tuples, which both tkinter and
# CustomTkinter accept directly. Nothing is smaller than 10pt (projector rule).

def f_wordmark():      return (DISPLAY, 26, "bold")
def f_tagline():       return (UI, 10, "normal")
def f_h1():            return (UI, 22, "bold")
def f_h2():            return (UI, 16, "bold")
def f_h3():            return (UI, 14, "bold")
def f_price():         return (UI, 15, "bold")
def f_total():         return (UI, 22, "bold")
def f_stat_value():    return (UI, 24, "bold")
def f_body():          return (UI, 13, "normal")
def f_button():        return (UI, 13, "bold")
def f_small():         return (UI, 11, "normal")
def f_micro():         return (UI, 10, "bold")
def f_badge():         return (UI, 11, "bold")
def f_glyph_lg():      return (UI, 32, "normal")
def f_mono():          return (MONO, 12, "normal")


# ---------------------------------------------------------------------------
# 5. ICON GLYPHS
# ---------------------------------------------------------------------------
# Basic Multilingual Plane characters ONLY.
# Tcl/Tk 8.6 is internally UCS-2, so anything above U+FFFF (which is most food
# emoji, e.g. U+1F355 pizza) can render as an empty box or raise an error.
# These all render reliably on Windows, macOS and Linux.

ICON_CHECK = "\u2713"   # check
ICON_CROSS = "\u2715"   # remove / close
ICON_PLUS = "\uff0b"   # fullwidth plus
ICON_MINUS = "\u2212"   # true minus sign
ICON_SEARCH = "\u2315"   # search
ICON_WARN = "\u26a0"   # warning
ICON_DOT = "\u25cf"   # veg / non-veg dot
ICON_DIAMOND = "\u25c6"   # ornament / bullet
ICON_BACK = "\u2039"   # back
ICON_RESET = "\u27f3"   # new order

RUPEE = "\u20b9"


def money(amount):
    """Format a number as an Indian-Rupee string, e.g. 260 -> '₹260.00'."""
    return f"{RUPEE}{amount:,.2f}"
