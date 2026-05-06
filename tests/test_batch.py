import pytest
from pathlib import Path
from unittest.mock import patch, MagicMock
from webp_python.batch import convert_single_file

def test_convert_single_file(tmp_path):
    input_webp = tmp_path / "test.webp"
    input_webp.touch()
    output_dir = tmp_path / "mp4"
    output_dir.mkdir()
    
    with patch("webp_python.batch.Webp") as mock_webp_class:
        mock_webp = mock_webp_class.return_value
        success, name, error = convert_single_file(input_webp, output_dir)
        
        assert success
        assert name == "test.webp"
        assert error is None
        assert mock_webp.convert.called

def test_convert_single_file_error(tmp_path):
    input_webp = tmp_path / "missing.webp"
    output_dir = tmp_path / "mp4"
    
    success, name, error = convert_single_file(input_webp, output_dir)
    assert not success
    assert name == "missing.webp"
    assert error is not None
