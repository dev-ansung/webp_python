# webp-python

Lightweight library for processing animated WebP files.

## Prerequisites

- Python 3.14+
- [ffmpeg](https://ffmpeg.org/) (required for conversion)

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

```
usage: webp-python [-h] [-i] [-o OUTPUT] file

WebP Inspection and Conversion Tool

positional arguments:
  file                 Path to the WebP file to process.

options:
  -h, --help           show this help message and exit
  -i, --inspect        Pretty print metadata without conversion.
  -o, --output OUTPUT  Output path for the converted file (default: input.webp.mp4).
```