import pytest
from pathlib import Path
from PIL import Image
from webp_python.inspector import extract_webp_metadata

@pytest.fixture
def sample_webp(tmp_path):
    path = tmp_path / "test.webp"
    # Create a 2-frame animated WebP
    img1 = Image.new("RGBA", (10, 10), color="red")
    img2 = Image.new("RGBA", (10, 10), color="blue")
    img1.save(
        path,
        save_all=True,
        append_images=[img2],
        duration=100,
        loop=0
    )
    return path

def test_extract_metadata(sample_webp):
    metadata = extract_webp_metadata(sample_webp)
    assert "frames" in metadata
    assert len(metadata["frames"]) == 2
    assert metadata["frames"][0]["size"].width == 10
    assert metadata["frames"][0]["duration"] == 100
    assert metadata["frames"][1]["duration"] == 100
