from __future__ import annotations

from typing import Callable, Dict

import cv2
import numpy as np


def op_grayscale(image: np.ndarray) -> np.ndarray:
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


def op_blur(image: np.ndarray, ksize: int = 5) -> np.ndarray:
    k = max(1, int(ksize))
    if k % 2 == 0:
        k += 1
    return cv2.GaussianBlur(image, (k, k), 0)


def op_edges(image: np.ndarray, low_threshold: int = 100, high_threshold: int = 200) -> np.ndarray:
    gray = op_grayscale(image)
    return cv2.Canny(gray, low_threshold, high_threshold)


AVAILABLE_OPERATIONS: Dict[str, Callable[..., np.ndarray]] = {
    "grayscale": op_grayscale,
    "blur": op_blur,
    "edges": op_edges,
}

