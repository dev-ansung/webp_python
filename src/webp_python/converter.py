import subprocess
import os
import tempfile
import logging
import time
from pathlib import Path
from typing import Any

from PIL import Image
from webp_python.model import WebPMetadata

logger = logging.getLogger(__name__)


def convert_webp_to_mp4(
    input_path: str | Path,
    output_path: str | Path,
    metadata: WebPMetadata,
) -> Path:
    """
    Convert an animated WebP file to an MP4 video using ffmpeg.
    
    Args:
        input_path: Path to the source WebP file.
        output_path: Path to the target MP4 file.
        metadata: Metadata containing frame information.
        
    Returns:
        Path to the generated MP4 file.
    """
    input_path = Path(input_path)
    output_path = Path(output_path)
    start_time = time.perf_counter()

    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    # Ensure output has .mp4 extension
    if output_path.suffix.lower() != ".mp4":
        output_path = output_path.with_suffix(".mp4")

    frames_meta = metadata.get("frames", [])
    if not frames_meta:
        raise ValueError("No frames found in metadata.")

    logger.info(f"Extracting {len(frames_meta)} frames for conversion...")

    with tempfile.TemporaryDirectory() as tmp_dir_str:
        tmp_dir = Path(tmp_dir_str)
        frame_paths = []
        
        with Image.open(input_path) as im:
            for i in range(len(frames_meta)):
                im.seek(i)
                # Convert to RGBA to ensure consistency
                frame_path = tmp_dir / f"frame_{i:05d}.png"
                im.convert("RGBA").save(frame_path)
                frame_paths.append(frame_path)

        # Create concat list file for FFmpeg
        list_path = tmp_dir / "framelist.txt"
        with open(list_path, "w", encoding="utf-8") as f:
            for i, frame_path in enumerate(frame_paths):
                duration_ms = frames_meta[i].get("duration", 0)
                duration_sec = duration_ms / 1000.0
                # FFmpeg concat format requires forward slashes even on Windows
                f.write(f"file '{frame_path.as_posix()}'\n")
                f.write(f"duration {duration_sec:.6f}\n")
            
            # The last frame needs to be repeated to ensure its duration is respected
            f.write(f"file '{frame_paths[-1].as_posix()}'\n")

        logger.info(f"Running ffmpeg concat for {output_path}...")
        
        command = [
            "ffmpeg",
            "-y",
            "-f", "concat",
            "-safe", "0",
            "-i", str(list_path),
            "-c:v", "libx265",
            "-pix_fmt", "yuv420p",
            str(output_path)
        ]

        try:
            subprocess.run(command, check=True, capture_output=True, text=True)
            logger.info(f"Successfully converted to {output_path}")
        except subprocess.CalledProcessError as e:
            err_msg = e.stderr.strip() if e.stderr else "Unknown error"
            logger.error(f"FFmpeg failed:\n{err_msg}")
            raise RuntimeError(f"ffmpeg failed:\n{err_msg}") from e
        except FileNotFoundError:
            raise RuntimeError("ffmpeg command not found. Please install ffmpeg.")

        orig_size = input_path.stat().st_size / (1024 * 1024)
        out_size = output_path.stat().st_size / (1024 * 1024)
        duration = time.perf_counter() - start_time
        logger.info(f"Original WebP size: {orig_size:.2f} MB")
        logger.info(f"MP4 file size: {out_size:.2f} MB")
        logger.info(f"Conversion took: {duration:.2f} seconds")
        
        return output_path