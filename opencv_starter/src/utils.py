from __future__ import annotations

from pathlib import Path
from typing import Iterable, List, Tuple

import cv2
import numpy as np

from .config import IMAGE_EXTENSIONS


def is_image_file(path: Path) -> bool:
    return path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS


def find_images_recursively(root: Path) -> List[Path]:
    return [p for p in root.rglob("*") if is_image_file(p)]


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def read_image(path: Path) -> np.ndarray:
    img = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError(f"Failed to read image: {path}")
    return img


def write_image(path: Path, image: np.ndarray) -> None:
    ensure_dir(path.parent)
    ok = cv2.imwrite(str(path), image)
    if not ok:
        raise ValueError(f"Failed to write image: {path}")


def side_by_side(image_left: np.ndarray, image_right: np.ndarray) -> np.ndarray:
    # Resize right to match left height for fair visual comparison
    h_left, w_left = image_left.shape[:2]
    h_right, w_right = image_right.shape[:2]

    if h_left != h_right:
        scale = h_left / float(h_right)
        new_w = int(round(w_right * scale))
        resized_right = cv2.resize(image_right, (new_w, h_left), interpolation=cv2.INTER_AREA)
    else:
        resized_right = image_right

    # If channel counts differ (e.g., grayscale), convert to 3-channels for concatenation
    def to_bgr(img: np.ndarray) -> np.ndarray:
        if len(img.shape) == 2:
            return cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
        return img

    left_bgr = to_bgr(image_left)
    right_bgr = to_bgr(resized_right)
    return np.hstack([left_bgr, right_bgr])


def build_output_paths(input_path: Path, out_dir: Path, suffix: str, add_compare: bool = False) -> Tuple[Path, Path | None]:
    relative = input_path.stem + suffix + input_path.suffix
    output_path = out_dir / relative
    compare_path = None
    if add_compare:
        compare_path = out_dir / f"{input_path.stem}{suffix}_compare.jpg"
    return output_path, compare_path

