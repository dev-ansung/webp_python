from typing import NamedTuple, TypedDict


class Dimension(NamedTuple):
    """Represents the dimensions of an image frame."""
    width: int
    height: int


class WebPFrame(TypedDict):
    """Represents metadata for a single frame of a WebP image."""
    size: Dimension
    timestamp: int
    duration: int


class WebPMetadata(TypedDict):
    """Represents metadata for an entire WebP image."""
    frames: list[WebPFrame]
