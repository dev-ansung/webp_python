import json
from pathlib import Path
from typing import Optional

from .inspector import extract_webp_metadata
from .converter import convert_webp_to_mp4
from .model import WebPMetadata


class Webp:
    """A high-level interface for WebP image processing."""

    def __init__(self, path: str | Path):
        self.path = Path(path)
        self._metadata: Optional[WebPMetadata] = None

    @property
    def metadata(self) -> WebPMetadata:
        """Retrieve or extract metadata for the WebP file."""
        if self._metadata is None:
            self._metadata = extract_webp_metadata(self.path)
        return self._metadata

    @property
    def summary(self) -> dict:
        """Calculate summary statistics for the WebP file."""
        frames = self.metadata.get("frames", [])
        if not frames:
            return {}
        
        total_duration = sum(f.get("duration", 0) for f in frames)
        count = len(frames)
        avg_duration = total_duration / count if count > 0 else 0
        
        # Assume all frames have same dimensions as the first one for the summary
        first_frame = frames[0]
        width, height = first_frame["size"]
        
        return {
            "dimensions": f"{width}x{height}",
            "total_duration_ms": total_duration,
            "average_duration_ms": avg_duration,
            "frame_count": count
        }

    def inspect(self, pretty: bool = True) -> WebPMetadata:
        """
        Inspect the WebP file.
        
        Args:
            pretty: If True, prints the metadata as a formatted JSON string.
        """
        data = self.metadata
        if pretty:
            def default_serializer(obj):
                if hasattr(obj, "_asdict"):
                    return obj._asdict()
                raise TypeError(f"Object of type {obj.__class__.__name__} is not JSON serializable")
            print(json.dumps(data, indent=2, default=default_serializer))
        return data

    def convert(self, output: str | Path) -> Path:
        """
        Convert the WebP file to an MP4 video.
        
        Args:
            output: Path to the target MP4 file.
        """
        return convert_webp_to_mp4(self.path, output, self.metadata)
