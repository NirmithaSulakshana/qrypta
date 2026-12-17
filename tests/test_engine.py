import pytest
from PIL import Image

from qrypta import __version__
from qrypta.engine import build_qr, hex_to_rgb
from qrypta.templates import TEMPLATES


@pytest.mark.parametrize("name", list(TEMPLATES))
def test_every_template_builds_a_square_image(name):
    img = build_qr("https://example.com", name)
    assert img.width == img.height > 0
    assert img.mode == "RGB"


def test_custom_colours_override_template():
    default = build_qr("hello", "Classic")
    custom = build_qr("hello", "Classic", c1="#FF0000", bg="#00FF00")
    assert default.tobytes() != custom.tobytes()


def test_logo_changes_the_image(tmp_path):
    logo_file = tmp_path / "logo.png"
    Image.new("RGB", (80, 80), "red").save(logo_file)
    plain = build_qr("hello", "Rounded")
    with_logo = build_qr("hello", "Rounded", logo_path=str(logo_file))
    assert plain.tobytes() != with_logo.tobytes()


def test_png_and_jpg_can_be_saved(tmp_path):
    img = build_qr("hello", "Sunset")
    img.save(tmp_path / "a.png")
    img.convert("RGB").save(tmp_path / "a.jpg", "JPEG")
    assert (tmp_path / "a.png").stat().st_size > 0
    assert (tmp_path / "a.jpg").stat().st_size > 0


@pytest.mark.parametrize("bad", ["", "   "])
def test_empty_text_is_rejected(bad):
    with pytest.raises(ValueError):
        build_qr(bad)


def test_unknown_template_is_rejected():
    with pytest.raises(KeyError):
        build_qr("hello", "DoesNotExist")


def test_hex_to_rgb():
    assert hex_to_rgb("#FF8000") == (255, 128, 0)
    with pytest.raises(ValueError):
        hex_to_rgb("#FFF")


def test_version_is_semver_like():
    assert len(__version__.split(".")) == 3
