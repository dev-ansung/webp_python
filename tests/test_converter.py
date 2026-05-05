import pytest
from pathlib import Path
from unittest.mock import patch, MagicMock
from webp_python.converter import convert_webp_to_mp4
from webp_python.model import Dimension

@pytest.fixture
def mock_metadata():
    return {
        "frames": [
            {"size": Dimension(10, 10), "timestamp": 0, "duration": 100},
            {"size": Dimension(10, 10), "timestamp": 100, "duration": 100},
        ]
    }

@patch("subprocess.run")
@patch("PIL.Image.open")
@patch("pathlib.Path.stat")
def test_convert_webp_to_mp4(mock_stat, mock_image_open, mock_run, tmp_path, mock_metadata):
    # Mock Image.open to avoid actual file I/O for extraction loop
    mock_im = MagicMock()
    mock_image_open.return_value.__enter__.return_value = mock_im
    
    # Mock stat for input and output files
    mock_stat.return_value.st_size = 1024 * 1024
    
    input_path = tmp_path / "input.webp"
    input_path.touch()
    output_path = tmp_path / "output.mp4"
    
    # Run conversion
    result = convert_webp_to_mp4(input_path, output_path, mock_metadata)
    
    # Check if subprocess.run was called (ffmpeg)
    assert mock_run.called
    assert result == output_path
    assert output_path.suffix == ".mp4"
