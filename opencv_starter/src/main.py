from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any, Dict

from . import ops as ops_module
from .config import DEFAULT_SUFFIX, INPUT_DIR, OUTPUT_DIR
from .pipeline import process_all, process_single


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="OpenCV Starter CLI")

    subparsers = parser.add_subparsers(dest="command", required=True)

    # List operations
    subparsers.add_parser("ops", help="List available operations")

    # Run processing
    run = subparsers.add_parser("run", help="Run an operation on images")
    run.add_argument("--op", required=True, choices=sorted(ops_module.AVAILABLE_OPERATIONS.keys()))
    run.add_argument("--input", type=str, help="Path to a single input image")
    run.add_argument("--all", action="store_true", help="Process all images under data/input")
    run.add_argument("--out-dir", type=str, default=str(OUTPUT_DIR), help="Output directory")
    run.add_argument("--suffix", type=str, default=DEFAULT_SUFFIX, help="Suffix for output filenames")
    run.add_argument("--no-compare", action="store_true", help="Do not save side-by-side comparison image")

    # Operation-specific kwargs (simple key=value parsing)
    run.add_argument(
        "--op-args",
        type=str,
        default="",
        help="Operation arguments as key=value pairs separated by commas (e.g., ksize=7,low_threshold=50)",
    )

    return parser.parse_args()


def parse_kv_pairs(pairs: str) -> Dict[str, Any]:
    result: Dict[str, Any] = {}
    if not pairs:
        return result
    for token in pairs.split(","):
        token = token.strip()
        if not token:
            continue
        if "=" not in token:
            continue
        key, value = token.split("=", 1)
        key = key.strip()
        value = value.strip()
        # Best-effort type casting
        if value.isdigit():
            casted: Any = int(value)
        else:
            try:
                casted = float(value)
            except ValueError:
                if value.lower() in {"true", "false"}:
                    casted = value.lower() == "true"
                else:
                    casted = value
        result[key] = casted
    return result


def main() -> None:
    args = parse_args()

    if args.command == "ops":
        print("Available operations:")
        for name in sorted(ops_module.AVAILABLE_OPERATIONS.keys()):
            print(f"- {name}")
        return

    if args.command == "run":
        operation = ops_module.AVAILABLE_OPERATIONS[args.op]
        output_dir = Path(args.out_dir)
        save_compare = not args.no_compare
        op_kwargs = parse_kv_pairs(args.op_args)

        if args.all:
            results = process_all(
                input_dir=Path(INPUT_DIR),
                output_dir=output_dir,
                operation=operation,
                suffix=args.suffix,
                save_compare=save_compare,
                op_kwargs=op_kwargs,
            )
            print(f"Processed {len(results)} images. Outputs written to: {output_dir}")
            return

        if not args.input:
            raise SystemExit("Please provide --input path or use --all for batch processing.")

        out_path, compare_path = process_single(
            input_path=Path(args.input),
            output_dir=output_dir,
            operation=operation,
            suffix=args.suffix,
            save_compare=save_compare,
            op_kwargs=op_kwargs,
        )
        print(f"Saved: {out_path}")
        if compare_path:
            print(f"Saved comparison: {compare_path}")


if __name__ == "__main__":
    main()

