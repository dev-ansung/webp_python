import pytest
from PIL import Image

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
