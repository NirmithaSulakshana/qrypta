"""
Design templates.

Each template is a small dictionary:
    drawer : the shape of each QR block (square, rounded, dots, bars ...)
    mask   : colour style - "solid", "radial", "square", "horizontal" or "vertical"
    c1, c2 : colour 1 and colour 2 (solid uses only c1; gradients blend c1 -> c2)
    bg     : background colour

To add a design, add one line to TEMPLATES and open a pull request.
"""

from qrcode.image.styles.moduledrawers import (
    CircleModuleDrawer,
    GappedSquareModuleDrawer,
    HorizontalBarsDrawer,
    RoundedModuleDrawer,
    SquareModuleDrawer,
    VerticalBarsDrawer,
)

TEMPLATES = {
    "Classic":         dict(drawer=SquareModuleDrawer,       mask="solid",      c1="#000000", c2="#000000", bg="#FFFFFF"),
    "Rounded":         dict(drawer=RoundedModuleDrawer,      mask="solid",      c1="#1F2937", c2="#1F2937", bg="#FFFFFF"),
    "Dots":            dict(drawer=CircleModuleDrawer,       mask="solid",      c1="#0F766E", c2="#0F766E", bg="#FFFFFF"),
    "Gapped":          dict(drawer=GappedSquareModuleDrawer, mask="solid",      c1="#4338CA", c2="#4338CA", bg="#FFFFFF"),
    "Ocean":           dict(drawer=RoundedModuleDrawer,      mask="vertical",   c1="#0EA5E9", c2="#1E3A8A", bg="#F0F9FF"),
    "Sunset":          dict(drawer=CircleModuleDrawer,       mask="horizontal", c1="#F97316", c2="#DB2777", bg="#FFF7ED"),
    "Aurora":          dict(drawer=RoundedModuleDrawer,      mask="radial",     c1="#7C3AED", c2="#06B6D4", bg="#FFFFFF"),
    "Neon Night":      dict(drawer=CircleModuleDrawer,       mask="square",     c1="#22D3EE", c2="#A855F7", bg="#0B1020"),
    "Vertical Bars":   dict(drawer=VerticalBarsDrawer,       mask="solid",      c1="#B91C1C", c2="#B91C1C", bg="#FFFFFF"),
    "Horizontal Bars": dict(drawer=HorizontalBarsDrawer,     mask="solid",      c1="#065F46", c2="#065F46", bg="#FFFFFF"),
}
