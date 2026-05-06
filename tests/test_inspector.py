from webp_python.inspector import extract_webp_metadata


def test_extract_metadata(sample_webp):
    metadata = extract_webp_metadata(sample_webp)
    assert "frames" in metadata
    assert len(metadata["frames"]) == 2
    assert metadata["frames"][0]["size"].width == 10
    assert metadata["frames"][0]["duration"] == 100
    assert metadata["frames"][1]["duration"] == 100
