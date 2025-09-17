from __future__ import annotations

from pathlib import Path
from typing import Callable, Iterable, List, Tuple

import numpy as np

from .utils import (
    build_output_paths,
    find_images_recursively,
    read_image,
    side_by_side,
    write_image,
)


def process_single(
    input_path: Path,
    output_dir: Path,
    operation: Callable[..., np.ndarray],
    suffix: str,
    save_compare: bool = True,
    op_kwargs: dict | None = None,
) -> Tuple[Path, Path | None]:
    img = read_image(input_path)
    processed = operation(img, **(op_kwargs or {}))

    out_path, compare_path = build_output_paths(
        input_path=input_path, out_dir=output_dir, suffix=suffix, add_compare=save_compare
    )

    write_image(out_path, processed)
    if save_compare:
        comparison = side_by_side(img, processed)
        write_image(compare_path, comparison)  # type: ignore[arg-type]

    return out_path, compare_path


def process_all(
    input_dir: Path,
    output_dir: Path,
    operation: Callable[..., np.ndarray],
    suffix: str,
    save_compare: bool = True,
    op_kwargs: dict | None = None,
) -> List[Tuple[Path, Path | None, Path]]:
    results: List[Tuple[Path, Path | None, Path]] = []
    images = find_images_recursively(input_dir)
    for img_path in images:
        out_path, compare_path = process_single(
            input_path=img_path,
            output_dir=output_dir,
            operation=operation,
            suffix=suffix,
            save_compare=save_compare,
            op_kwargs=op_kwargs,
        )
        results.append((out_path, compare_path, img_path))
    return results

