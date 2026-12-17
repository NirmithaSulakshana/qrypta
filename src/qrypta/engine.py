"""
QR engine: turns text into a styled QR code image.

This module contains no GUI code, so it can be tested and reused on its own.
"""

import qrcode
from PIL import Image
from qrcode.constants import ERROR_CORRECT_H, ERROR_CORRECT_M
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.colormasks import (
    HorizontalGradiantColorMask,
    RadialGradiantColorMask,
    SolidFillColorMask,
    SquareGradiantColorMask,
    VerticalGradiantColorMask,
)

from .templates import TEMPLATES


def hex_to_rgb(hex_colour):
    """Convert '#RRGGBB' into an (R, G, B) tuple such as (255, 0, 128)."""
    h = hex_colour.lstrip("#")
    if len(h) != 6:
        raise ValueError(f"Expected a colour like '#RRGGBB', got {hex_colour!r}")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def make_color_mask(kind, c1, c2, bg):
    """Create the colour mask object that matches a template's 'mask' type."""
    c1, c2, bg = hex_to_rgb(c1), hex_to_rgb(c2), hex_to_rgb(bg)

    if kind == "radial":        # colour 1 in the centre, colour 2 at the edges
        return RadialGradiantColorMask(back_color=bg, center_color=c1, edge_color=c2)
    if kind == "square":        # same idea with square rings
        return SquareGradiantColorMask(back_color=bg, center_color=c1, edge_color=c2)
    if kind == "horizontal":    # colour 1 on the left -> colour 2 on the right
        return HorizontalGradiantColorMask(back_color=bg, left_color=c1, right_color=c2)
    if kind == "vertical":      # colour 1 on top -> colour 2 at the bottom
        return VerticalGradiantColorMask(back_color=bg, top_color=c1, bottom_color=c2)
    return SolidFillColorMask(back_color=bg, front_color=c1)


def build_qr(text, template_name="Classic", c1=None, c2=None, bg=None,
             logo_path=None, box_size=12, border=3):
    """
    Turn `text` into a styled QR code and return it as a PIL image.

    text          : the web address or any text to encode
    template_name : a key of TEMPLATES
    c1, c2, bg    : optional colours that override the template's colours
    logo_path     : optional image placed in the centre of the QR code
    box_size      : pixels per QR block (bigger = larger, sharper image)
    border        : width of the empty margin, measured in blocks
    """
    if not text or not text.strip():
        raise ValueError("Text must not be empty")
    if template_name not in TEMPLATES:
        raise KeyError(f"Unknown template: {template_name!r}")

    t = TEMPLATES[template_name]
    c1 = c1 or t["c1"]
    c2 = c2 or t["c2"]
    bg = bg or t["bg"]

    qr = qrcode.QRCode(
        # A logo hides part of the code, so use the highest error correction
        # (H, ~30% repairable). Without a logo, M gives a simpler code.
        error_correction=ERROR_CORRECT_H if logo_path else ERROR_CORRECT_M,
        box_size=box_size,
        border=border,
    )
    qr.add_data(text)
    qr.make(fit=True)           # fit=True picks the smallest QR version that fits

    styled = qr.make_image(
        image_factory=StyledPilImage,
        module_drawer=t["drawer"](),
        color_mask=make_color_mask(t["mask"], c1, c2, bg),
    )
    img = styled.get_image().convert("RGB")

    if logo_path:
        img = _add_logo(img, logo_path, bg)
    return img


def _add_logo(img, logo_path, bg):
    """Paste a logo (~22% of the width) in the centre, on a small background plate."""
    logo = Image.open(logo_path).convert("RGBA")
    logo.thumbnail((int(img.width * 0.22),) * 2, Image.LANCZOS)

    pad = 8
    plate = Image.new("RGBA", (logo.width + pad * 2, logo.height + pad * 2), hex_to_rgb(bg) + (255,))
    plate.paste(logo, (pad, pad), logo)

    pos = ((img.width - plate.width) // 2, (img.height - plate.height) // 2)
    img.paste(plate, pos, plate)
    return img
