import argparse
import logging
import sys
from pathlib import Path

from webp_python import Webp
from webp_python.batch import run_batch_conversion

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s",
    stream=sys.stdout,
)
logger = logging.getLogger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(description="WebP Inspection and Conversion Tool")
    parser.add_argument("path", help="Path to a WebP file or a directory containing WebP files.")
    parser.add_argument(
        "-i", "--inspect", 
        action="store_true", 
        help="Show summary (dimensions, duration, etc.) without conversion (ignored for directories)."
    )
    parser.add_argument(
        "-o", "--output", 
        help="Output path for single file conversion (default: input.webp.mp4)."
    )
    parser.add_argument(
        "-t", "--threads", 
        type=int, 
        default=4, 
        help="Number of concurrent threads for batch conversion (default: 4)."
    )
    
    args = parser.parse_args()
    input_path = Path(args.path)

    if not input_path.exists():
        logger.error(f"Path not found: {input_path}")
        sys.exit(1)

    if input_path.is_dir():
        # Batch conversion mode
        success_count, total_count = run_batch_conversion(input_path, args.threads)
        if total_count == 0:
            logger.info(f"No .webp files found in {input_path}")
        else:
            print(f"\nBatch conversion complete!")
            print(f"Successfully converted: {success_count}/{total_count}")
        return

    # Single file mode
    try:
        webp = Webp(input_path)
        summary = webp.summary
        
        if summary:
            logger.info(f"Dimensions: {summary['dimensions']}")
            logger.info(f"Total Duration: {summary['total_duration_ms'] / 1000.0:.2f}s")
            logger.info(f"Average Frame Duration: {summary['average_duration_ms']:.2f}ms")
            logger.info(f"Frame Count: {summary['frame_count']}")
        
        if args.inspect:
            # Summary is already printed above
            pass
        else:
            # Default action is conversion
            output_path = Path(args.output) if args.output else input_path.with_name(input_path.name + ".mp4")
            logger.info(f"Converting {input_path.name} to MP4...")
            webp.convert(output_path)
            logger.info(f"Conversion complete: {output_path}")

    except Exception as e:
        logger.error(f"An error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
