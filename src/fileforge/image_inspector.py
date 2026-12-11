from pathlib import Path
from PIL import Image, UnidentifiedImageError

def inspect_image(path: str | Path) -> dict:
    file_path = Path(path).expanduser()

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if not file_path.is_file():
        raise IsADirectoryError(f"Not a file: {file_path}")

    try:
        with Image.open(file_path) as image:
            image_info: dict[str, str | int | float] = {
                "name": file_path.name,
                "format": image.format or "Unknown",
                "width": image.width,
                "height": image.height,
                "mode": image.mode,
                "size_bytes": file_path.stat().st_size,
            }

    except UnidentifiedImageError as error:
        raise ValueError(f"Unsupported image: {file_path.name}") from error

    image_info["size_kb"] = round(image_info["size_bytes"] / 1024, 2)
    return image_info
