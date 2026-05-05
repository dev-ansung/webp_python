from pathlib import Path
from PIL import Image

from webp_python.model import WebPMetadata, WebPFrame, Dimension


def extract_webp_metadata(file_path: str | Path) -> WebPMetadata:
    """Extract metadata from a WebP file using Pillow."""
    with Image.open(file_path) as im:
        metadata: WebPMetadata = {"frames": []}
        n_frames = getattr(im, "n_frames", 1)
        
        for frame_idx in range(n_frames):
            im.seek(frame_idx)
            # Ensure frame is loaded and disposal/blend are handled
            im.load()
            
            frame_info: WebPFrame = {
                "size": Dimension(width=im.width, height=im.height),
                "timestamp": im.info.get("timestamp", 0),
                "duration": im.info.get("duration", 0),
            }
            metadata["frames"].append(frame_info)
            
        return metadata
