import pytest
from fileforge.image_inspector import inspect_image
from PIL import Image

def test_inspect_returns_dimensions(tmp_path):
    sample = Image.new("RGB", (800, 600))
    sample_path = tmp_path / "sample.png"
    sample.save(sample_path)
    image_info = inspect_image(sample_path)
    assert image_info["format"] == "PNG"
    assert image_info["width"] == 800
    assert image_info["height"] == 600
    assert image_info["mode"] == "RGB"

def test_file_not_found(tmp_path):
    file_path = tmp_path / "missing.png"
    with pytest.raises(FileNotFoundError):
        inspect_image(file_path)

def test_directory_instead_of_file(tmp_path):
    file_path = tmp_path
    with pytest.raises(IsADirectoryError):
        inspect_image(file_path)

def test_unsupported_image_format(tmp_path):
    file_path = tmp_path / "sample.txt"
    file_path.write_text("Hello")
    with pytest.raises(ValueError):
        inspect_image(file_path)
