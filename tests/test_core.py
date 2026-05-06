import pytest
from unittest.mock import patch, MagicMock
from webp_python import Webp

def test_webp_init(sample_webp):
    webp = Webp(sample_webp)
    assert webp.path == sample_webp
    assert webp._metadata is None

def test_webp_metadata_caching(sample_webp):
    webp = Webp(sample_webp)
    metadata = webp.metadata
    assert len(metadata["frames"]) == 2
    assert webp._metadata is not None
    # Second access should use cached metadata
    assert webp.metadata is metadata

def test_webp_summary(sample_webp):
    webp = Webp(sample_webp)
    summary = webp.summary
    assert summary["dimensions"] == "10x10"
    assert summary["total_duration_ms"] == 200
    assert summary["frame_count"] == 2
    assert summary["average_duration_ms"] == 100

@patch("webp_python.core.convert_webp_to_mp4")
def test_webp_convert(mock_convert, sample_webp):
    webp = Webp(sample_webp)
    mock_convert.return_value = "output.mp4"
    result = webp.convert("output.mp4")
    assert mock_convert.called
    assert result == "output.mp4"
