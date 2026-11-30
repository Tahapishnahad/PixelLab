from PIL import Image, ImageColor
from pixellab.processor import *
import pytest

def test_get_image_info(tmp_path):
    image_path = tmp_path / "test.png"

    image = Image.new("RGB", (600, 400))
    image.save(image_path)
    image.close()

    with Image.open(image_path) as opened_image:
        result = get_image_info(opened_image, image_path)

    assert result["width"] == 600
    assert result["height"] == 400
    assert result["mode"] == "RGB"
    assert result["format"] == "PNG"
    assert result["size_bytes"] == image_path.stat().st_size

    image_path = tmp_path / "test.png"

    image = Image.new("LA", (500, 500))
    image.save(image_path)
    image.close()

    with Image.open(image_path) as opened_image:
        result = get_image_info(opened_image, image_path)

    assert result["width"] == 500
    assert result["height"] == 500
    assert result["mode"] == "LA"
    assert result["format"] == "PNG"
    assert result["size_bytes"] == image_path.stat().st_size

def test_resize_image(tmp_path):
    image_path = tmp_path / "temp.png"

    image = Image.new("RGB", (400, 400))
    image.save(image_path)
    image.close()

    with Image.open(image_path) as opened_image:
        result = resize_image(opened_image, (100, 100))

    assert result.size == (100, 100)
    with Image.open(image_path) as original:
        assert original.size == (400, 400)

    with pytest.raises(ValueError):
        resize_image(image=image, size=(-100, 434))

    with pytest.raises(ValueError):
        resize_image(image=image, size=(100,))

    with pytest.raises(ValueError):
        resize_image(image=image, size=(0, 434))

    with pytest.raises(TypeError):
        resize_image(image=image, size=("", True))

    with pytest.raises(TypeError):
        resize_image(image=image, size=(False, True))

    with pytest.raises(ValueError):
        resize_image(image=image, size=(9, 10, 10))

    with pytest.raises(TypeError):
        resize_image(image=image, size=[100, 200])

def test_rotate_image(tmp_path):
    image_path = tmp_path / "temp.png"

    image = Image.new(mode="RGB", size=(100, 200))
    image.save(image_path)
    image.close()

    with Image.open(image_path) as opened_image:
        result = rotate_image(image=opened_image, angle=90)

    assert result.size[0] == 200
    assert result.size[1] == 100

    with Image.open(image_path) as opened_image:
        result = rotate_image(image=opened_image, angle=-90)

    assert result.size[0] == 200
    assert result.size[1] == 100

    with pytest.raises(TypeError):
        rotate_image(image, "Unknown angle")

    with pytest.raises(TypeError):
        rotate_image(image, True)

    with pytest.raises(ValueError):
        rotate_image(image, float("nan"))

    with pytest.raises(ValueError):
        rotate_image(image, float("inf"))

def test_grayscale_image(tmp_path):
    image_path = tmp_path / "temp.png"

    image = Image.new(mode="RGB", size=(100, 200))
    image.save(image_path)
    image.close()

    with Image.open(image_path) as opened_image:
        result = grayscale_image(image=opened_image)

    assert result.mode == "L"

    image = Image.new(mode="RGBA", size=(100, 200))
    image.save(image_path)
    image.close()

    with Image.open(image_path) as opened_image:
        result = grayscale_image(image=opened_image)

    assert result.mode == "LA"

    image = Image.new(mode="LA", size=(100, 200))
    image.save(image_path)
    image.close()

    with Image.open(image_path) as opened_image:
        result = grayscale_image(image=opened_image)

    assert result.mode == "LA"

    image = Image.new(mode="L", size=(100, 200))
    image.save(image_path)
    image.close()

    with Image.open(image_path) as opened_image:
        result = grayscale_image(image=opened_image)

    assert result.mode == "L"

def test_color_card(tmp_path):
    path = tmp_path / "test.jpeg"

    image = color_card(color="red", size=(200, 200), color_mode="RGB")
    image.save(path)
    image.close()

    with Image.open(path) as img:
        assert (img.getpixel((0, 0))) == (254, 0, 0)
        assert img.size == (200, 200)
        assert img.mode == "RGB"

    image = color_card(color="yellow", size=(300, 200), color_mode="L")
    image.save(path)
    image.close()

    with Image.open(path) as img:
        assert (img.getpixel((0, 0))) == 226
        assert img.size == (300, 200)
        assert img.mode == "L"

    with pytest.raises(ValueError):
        color_card(color="red", size=(-100, 434), color_mode="RGB")

    with pytest.raises(ValueError):
        color_card(color="red", size=(100,), color_mode="RGB")

    with pytest.raises(ValueError):
        color_card(color="red", size=(0, 434), color_mode="RGB")

    with pytest.raises(TypeError):
        color_card(color="red", size=("", True), color_mode="RGB")

    with pytest.raises(TypeError):
        color_card(color="red", size=(False, True), color_mode="RGB")

    with pytest.raises(ValueError):
        color_card(color="red", size=(9, 10, 10), color_mode="RGB")

    with pytest.raises(TypeError):
        color_card(color="red", size=[100, 200], color_mode="RGB")

    with pytest.raises(ValueError):
        color_card(color="undefined_color", size=[200, 200], color_mode="RGB")

    with pytest.raises(ValueError):
        color_card(color="red", size=[200, 200], color_mode="UNDEFINED")


