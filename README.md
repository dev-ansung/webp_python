# webp-python

Lightweight CLI tool and library for processing animated WebP files.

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

Or run with `uvx` without installation

```bash
uvx --from git+https://github.com/dev-ansung/webp_python webp-python image.webp
```

## Usage

### CLI 

```
usage: webp-python [-h] [-i] [-o OUTPUT] file

WebP Inspection and Conversion Tool

positional arguments:
  file                 Path to the WebP file to process.

options:
  -h, --help           show this help message and exit
  -i, --inspect        Show file summary (dimensions, duration, etc.) without conversion.
  -o, --output OUTPUT  Output path for the converted file (default: input.webp.mp4).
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