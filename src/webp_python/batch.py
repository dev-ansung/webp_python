import logging
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import List, Tuple, Optional
from tqdm import tqdm

from .core import Webp

logger = logging.getLogger(__name__)

def convert_single_file(webp_path: Path, output_dir: Path) -> Tuple[bool, str, Optional[str]]:
    """Worker function for batch conversion."""
    try:
        webp = Webp(webp_path)
        output_path = output_dir / f"{webp_path.stem}.mp4"
        webp.convert(output_path)
        return True, webp_path.name, None
    except Exception as e:
        return False, webp_path.name, str(e)

def run_batch_conversion(input_dir: Path, threads: int = 4) -> Tuple[int, int]:
    """Execute batch conversion on a directory."""
    input_dir = Path(input_dir)
    output_dir = input_dir / "mp4"
    output_dir.mkdir(exist_ok=True)
    
    webp_files = list(input_dir.glob("*.webp"))
    if not webp_files:
        return 0, 0

    results = []
    with ThreadPoolExecutor(max_workers=threads) as executor:
        futures = {executor.submit(convert_single_file, f, output_dir): f for f in webp_files}
        
        for future in tqdm(as_completed(futures), total=len(webp_files), desc="Converting"):
            success, name, error = future.result()
            if not success:
                logger.error(f"Failed to convert {name}: {error}")
            results.append(success)

    return sum(results), len(webp_files)
