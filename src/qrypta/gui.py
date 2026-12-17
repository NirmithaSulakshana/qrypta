"""
Tkinter user interface for QRYPTA.

Layout lesson (why the preview never grows):
  * The preview area and the QR image inside it have FIXED pixel sizes.
  * The action buttons are packed BEFORE the preview, so they always keep space.
  * The preview widget is never measured and re-sized from its own size.
"""

import sys
from pathlib import Path

from PIL import Image

from . import __version__
from .engine import build_qr
from .templates import TEMPLATES

# Look & feel
BG_PAGE = "#F3F4F6"
CARD = "#FFFFFF"
ACCENT = "#4F46E5"
TEXT = "#111827"
MUTED = "#6B7280"

# Fixed sizes (pixels)
PREVIEW_BOX = 380       # grey square area
IMG_SIDE = 360          # QR image shown inside it
SAVE_SIDE = 1024        # size of the exported file


def _icon_path():
    """Locate icon.ico both when running from source and when frozen by PyInstaller."""
    if getattr(sys, "frozen", False):
        return Path(sys._MEIPASS) / "assets" / "icon.ico"
    return Path(__file__).resolve().parents[2] / "assets" / "icon.ico"


def main():
    # Tkinter is imported here so the engine can be used and tested without a display.
    import tkinter as tk
    from tkinter import colorchooser, filedialog, messagebox, ttk

    from PIL import ImageTk

    root = tk.Tk()
    root.title(f"QRYPTA {__version__}")
    root.geometry("960x700")
    root.minsize(920, 660)
    root.configure(bg=BG_PAGE)
    try:
        root.iconbitmap(str(_icon_path()))
    except tk.TclError:
        pass  # a missing icon should never stop the app

    style = ttk.Style(root)
    try:
        style.theme_use("clam")
    except tk.TclError:
        pass
    style.configure("Card.TFrame", background=CARD)
    style.configure("Head.TLabel", background=CARD, foreground=TEXT, font=("Segoe UI", 11, "bold"))
    style.configure("Muted.TLabel", background=CARD, foreground=MUTED, font=("Segoe UI", 9))
    style.configure("Accent.TButton", background=ACCENT, foreground="white",
                    font=("Segoe UI", 10, "bold"), padding=8, borderwidth=0)
    style.map("Accent.TButton", background=[("active", "#4338CA")])
    style.configure("Soft.TButton", font=("Segoe UI", 9), padding=5)

    # Application state. Tk does not keep its own reference to images, so
    # "photo" and "thumbs" must be stored here or they would disappear.
    state = {
        "template": tk.StringVar(value="Classic"),
        "c1": None, "c2": None, "bg": None,     # None = use the template's colour
        "logo": None,
        "image": None,
        "photo": None,
        "thumbs": {},
    }

    left = ttk.Frame(root, style="Card.TFrame", padding=16)
    left.pack(side="left", fill="y", padx=(14, 7), pady=14)
    right = ttk.Frame(root, style="Card.TFrame", padding=16)
    right.pack(side="right", fill="both", expand=True, padx=(7, 14), pady=14)

    # ---- Right panel (built first so the buttons keep their space) ----------
    ttk.Label(right, text="Preview", style="Head.TLabel").pack(anchor="w")
    btns = ttk.Frame(right, style="Card.TFrame")
    btns.pack(side="bottom", fill="x", pady=(8, 0))
    status = ttk.Label(right, text="", style="Muted.TLabel")
    status.pack(side="bottom", anchor="w")

    preview_box = tk.Frame(right, bg="#E5E7EB", width=PREVIEW_BOX, height=PREVIEW_BOX)
    preview_box.pack(pady=10)
    preview_box.pack_propagate(False)           # keep the fixed size
    preview = tk.Label(preview_box, bg="#E5E7EB")
    preview.pack(expand=True)

    # ---- Helpers --------------------------------------------------------------
    def current_colours():
        t = TEMPLATES[state["template"].get()]
        return (state["c1"] or t["c1"], state["c2"] or t["c2"], state["bg"] or t["bg"])

    def generate():
        data = text_box.get("1.0", "end").strip()
        if not data:
            status.configure(text="Please enter some text or a web address.")
            return False
        try:
            c1, c2, bg = current_colours()
            img = build_qr(data, state["template"].get(), c1, c2, bg, state["logo"])
        except Exception as exc:  # noqa: BLE001 - show any failure (e.g. bad logo) to the user
            messagebox.showerror("Could not generate", str(exc))
            return False
        state["image"] = img
        shown = img.resize((IMG_SIDE, IMG_SIDE), Image.LANCZOS)
        state["photo"] = ImageTk.PhotoImage(shown)
        preview.configure(image=state["photo"])
        status.configure(text=f"Generated  -  template: {state['template'].get()}")
        return True

    def save():
        if not generate():
            return
        path = filedialog.asksaveasfilename(
            title="Save QR code",
            defaultextension=".png",
            initialfile="qrcode",
            filetypes=[("PNG image", "*.png"), ("JPEG image", "*.jpg *.jpeg")],
        )
        if not path:
            return
        big = state["image"].resize((SAVE_SIDE, SAVE_SIDE), Image.LANCZOS)
        try:
            if path.lower().endswith((".jpg", ".jpeg")):
                big.convert("RGB").save(path, "JPEG", quality=95)
            else:
                big.save(path, "PNG")
        except OSError as exc:
            messagebox.showerror("Save failed", str(exc))
            return
        status.configure(text=f"Saved to {path}")
        messagebox.showinfo("Saved", f"QR code saved to:\n{path}")

    ttk.Button(btns, text="Generate QR Code", style="Accent.TButton",
               command=generate).pack(side="left", expand=True, fill="x", padx=(0, 6))
    ttk.Button(btns, text="Download / Save", style="Accent.TButton",
               command=save).pack(side="left", expand=True, fill="x")

    # ---- Left panel, step 1: text input --------------------------------------
    ttk.Label(left, text="1. Enter web address or text", style="Head.TLabel").pack(anchor="w")
    text_box = tk.Text(left, width=44, height=4, font=("Segoe UI", 10),
                       relief="solid", borderwidth=1, wrap="word")
    text_box.pack(pady=(6, 14), fill="x")
    text_box.insert("1.0", "https://www.example.com")

    # ---- Step 2: template picker ---------------------------------------------
    ttk.Label(left, text="2. Choose a design template", style="Head.TLabel").pack(anchor="w")
    grid = ttk.Frame(left, style="Card.TFrame")
    grid.pack(pady=(6, 10), anchor="w")

    template_buttons = {}
    swatches = {}

    def update_swatches():
        c1, c2, bg = current_colours()
        swatches["c1"].configure(bg=c1)
        swatches["c2"].configure(bg=c2)
        swatches["bg"].configure(bg=bg)

    def select_template(name):
        state["template"].set(name)
        state["c1"] = state["c2"] = state["bg"] = None
        for n, b in template_buttons.items():
            b.configure(bg=ACCENT if n == name else CARD)
        update_swatches()
        generate()

    for i, name in enumerate(TEMPLATES):
        thumb = build_qr("QR", name, box_size=3, border=1).resize((54, 54), Image.NEAREST)
        photo = ImageTk.PhotoImage(thumb)
        state["thumbs"][name] = photo
        cell = tk.Frame(grid, bg=CARD)
        cell.grid(row=i // 5, column=i % 5, padx=3, pady=3)
        # "n=name" freezes the current name; otherwise every button would use the last one.
        btn = tk.Button(cell, image=photo, bg=CARD, relief="flat", bd=0, padx=3, pady=3,
                        cursor="hand2", command=lambda n=name: select_template(n))
        btn.pack()
        tk.Label(cell, text=name, bg=CARD, fg=MUTED, font=("Segoe UI", 7), wraplength=62).pack()
        template_buttons[name] = btn

    # ---- Step 3: colours and logo --------------------------------------------
    ttk.Label(left, text="3. Customise (optional)", style="Head.TLabel").pack(anchor="w", pady=(6, 0))
    col_row = ttk.Frame(left, style="Card.TFrame")
    col_row.pack(anchor="w", pady=(6, 4))

    def pick_colour(key, label):
        current = dict(zip(("c1", "c2", "bg"), current_colours()))[key]
        _rgb, hex_value = colorchooser.askcolor(color=current, title=label)
        if hex_value:
            state[key] = hex_value
            update_swatches()
            generate()

    for i, (key, label) in enumerate([("c1", "Colour 1"), ("c2", "Colour 2"), ("bg", "Background")]):
        f = ttk.Frame(col_row, style="Card.TFrame")
        f.grid(row=0, column=i, padx=(0, 14))
        sw = tk.Button(f, width=4, relief="solid", bd=1, cursor="hand2",
                       command=lambda k=key, lb=label: pick_colour(k, lb))
        sw.pack()
        swatches[key] = sw
        ttk.Label(f, text=label, style="Muted.TLabel").pack()

    logo_label = ttk.Label(left, text="No logo", style="Muted.TLabel")

    def choose_logo():
        path = filedialog.askopenfilename(
            title="Choose a logo image",
            filetypes=[("Images", "*.png *.jpg *.jpeg *.bmp *.gif"), ("All files", "*.*")],
        )
        if path:
            state["logo"] = path
            logo_label.configure(text="Logo: " + Path(path).name)
            generate()

    def remove_logo():
        state["logo"] = None
        logo_label.configure(text="No logo")
        generate()

    logo_row = ttk.Frame(left, style="Card.TFrame")
    logo_row.pack(anchor="w", pady=(8, 0))
    ttk.Button(logo_row, text="Add centre logo", style="Soft.TButton", command=choose_logo).pack(side="left")
    ttk.Button(logo_row, text="Remove", style="Soft.TButton", command=remove_logo).pack(side="left", padx=6)
    logo_label.pack(anchor="w", pady=(4, 0))

    root.bind("<Control-Return>", lambda event: generate())
    select_template("Classic")
    root.mainloop()


if __name__ == "__main__":
    main()
