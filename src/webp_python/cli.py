import argparse
import logging
import sys
from pathlib import Path

from webp_python.inspector import extract_webp_metadata
from webp_python.converter import convert_webp_to_mp4

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s",
    stream=sys.stdout,
)
logger = logging.getLogger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(description="WebP Inspection and Conversion Tool")
    parser.add_argument("file", help="Path to the WebP file to process.")
    parser.add_argument(
        "-i", "--inspect", 
        action="store_true", 
        help="Pretty print metadata without conversion."
    )
    parser.add_argument(
        "-o", "--output", 
        help="Output path for the converted file (default: input.webp.mp4)."
    )
    
    args = parser.parse_args()
    input_path = Path(args.file)

    if not input_path.exists():
        logger.error(f"File not found: {input_path}")
        sys.exit(1)

    try:
        metadata = extract_webp_metadata(input_path)
        
        if args.inspect:
            logger.info(f"Metadata extracted: {len(metadata['frames'])} frames found.")
            import json
            def default_serializer(obj):
                if hasattr(obj, "_asdict"):
                    return obj._asdict()
                raise TypeError(f"Object of type {obj.__class__.__name__} is not JSON serializable")
            
            print(json.dumps(metadata, indent=2, default=default_serializer))
        else:
            # Default action is conversion
            output_path = Path(args.output) if args.output else input_path.with_name(input_path.name + ".mp4")
            logger.info(f"Converting {input_path.name} to MP4...")
            convert_webp_to_mp4(input_path, output_path, metadata)
            logger.info(f"Conversion complete: {output_path}")

    except Exception as e:
        logger.error(f"An error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
