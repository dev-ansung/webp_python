from webp_python.model import Dimension, WebPFrame, WebPMetadata

def test_dimension():
    dim = Dimension(width=100, height=200)
    assert dim.width == 100
    assert dim.height == 200
    assert dim._asdict() == {"width": 100, "height": 200}

def test_metadata_structure():
    frame: WebPFrame = {
        "size": Dimension(10, 10),
        "timestamp": 0,
        "duration": 50
    }
    meta: WebPMetadata = {"frames": [frame]}
    assert len(meta["frames"]) == 1
    assert meta["frames"][0]["duration"] == 50
