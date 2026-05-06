# webp-python

Lightweight CLI tool and library for processing animated WebP files. Support multi-threaded batch conversion.

Unlike alternatives that uses fixed frame rates, webp-python uses actual frame durations from the WebP file to ensure lossless conversion.

## Prerequisites

- Python 3.14+
- [uv](https://docs.astral.sh/uv/) - Python package and dependency manager
- [pillow](https://pillow.readthedocs.io/en/stable/) - Image processing library with WebP support
- [ffmpeg](https://formulae.brew.sh/formula/ffmpeg) - Video conversion tool

## Quick Start

Install webp-python with `uv`
```bash
uv tool install git+https://github.com/dev-ansung/webp_python
```

Convert WebP to MP4

```bash
uv run webp-python image.webp
```

Convert multiple WebP files in a directory to MP4 using multi-threaded batch conversion:

```bash
webp-python ./input_dir
```

This will process all `.webp` files in the directory and output MP4 files to `./input_dir/mp4/`.

Or run with `uvx` without installation

```bash
uvx --from git+https://github.com/dev-ansung/webp_python webp-python image.webp
```

## Usage

### CLI

```bash
usage: webp-python [-h] [-i] [-o OUTPUT] [-t THREADS] path

WebP Inspection and Conversion Tool

positional arguments:
  path                  Path to a WebP file or a directory containing WebP files.

options:
  -h, --help            show this help message and exit
  -i, --inspect         Show summary (dimensions, duration, etc.) without conversion (ignored for directories).
  -o, --output OUTPUT   Output path for single file conversion (default: input.webp.mp4).
  -t, --threads THREADS
                        Number of concurrent threads for batch conversion (default: 4).
```

### Library

Add `webp-python` from GitHub:
```bash
uv add "webp-python @ git+https://github.com/dev-ansung/webp_python"
```

```python
from webp_python import Webp

# Example
webp = Webp("input.webp")

# Show summary (dimensions, duration, frame count)
print(webp.summary)

# Convert to MP4
webp.convert("output.mp4")
```