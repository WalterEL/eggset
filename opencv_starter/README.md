## OpenCV Starter Project (Python)

A minimal, extendable OpenCV project scaffold. It includes a CLI to load images from `data/input`, apply basic operations (grayscale, blur, edges), and save results to `data/output` with side-by-side comparisons for quick visual checks.

### Folder Structure

```
opencv_starter/
  ├─ src/
  │  ├─ main.py           # CLI entrypoint
  │  ├─ ops.py            # Image operations you can extend
  │  ├─ pipeline.py       # Batch/single processing logic
  │  ├─ utils.py          # IO helpers, comparisons
  │  └─ config.py         # Default paths and constants
  ├─ data/
  │  ├─ input/            # Put your source images here
  │  └─ output/           # Processed results are written here
  └─ README.md
```

### Requirements

- Python 3.8+
- OpenCV for Python (cv2)

Install in your own local virtual environment, e.g.:

```bash
pip install opencv-python
```

### Usage

From the project root `opencv_starter/`:

1) Process a single image and save side-by-side comparison (original vs processed):

```bash
python src/main.py run --op grayscale --input data/input/your_image.jpg
```

2) Batch process all images under `data/input` recursively:

```bash
python src/main.py run --op edges --all
```

3) Choose output suffix and output directory (optional):

```bash
python src/main.py run --op blur --all \
  --suffix _blur \
  --out-dir data/output
```

4) List available operations:

```bash
python src/main.py ops
```

### Notes

- Side-by-side comparison images are saved with `*_compare.jpg` so you can quickly check processing effects.
- Extend `src/ops.py` to add your own functions. Register them in `AVAILABLE_OPERATIONS`.
- Supported image extensions by default: `.jpg`, `.jpeg`, `.png`, `.bmp`, `.tiff`, `.tif`.

