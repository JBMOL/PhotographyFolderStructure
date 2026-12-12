from pathlib import Path
from typing import Dict, Tuple
import json

DEFAULT_PATH: Path = Path.home() / "Documents"

if not DEFAULT_PATH.exists():
    DEFAULT_PATH = Path.home()

CONFIG_FILE: Path = Path.home() / ".photography_folder_creator.json"

MONTHS: Dict[int, str] = {
    1: "01_January",
    2: "02_February",
    3: "03_March",
    4: "04_April",
    5: "05_May",
    6: "06_June",
    7: "07_July",
    8: "08_August",
    9: "09_September",
    10: "10_October",
    11: "11_November",
    12: "12_December",
}

SUBFOLDERS: Tuple[str, ...] = ("ARW", "JPG", "MP4")


def get_last_used_path() -> Path:
    """
    Retrieve the last used directory path from configuration.
    
    Returns:
        The last used path, or the default path if no previous path exists.
    """
    try:
        if CONFIG_FILE.exists():
            with open(CONFIG_FILE, 'r') as f:
                config = json.load(f)
                last_path = config.get("last_path")
                if last_path and Path(last_path).exists():
                    return Path(last_path)
    except (json.JSONDecodeError, KeyError, IOError):
        pass
    
    return DEFAULT_PATH


def save_last_used_path(path: str) -> None:
    """
    Save the last used directory path to configuration.
    
    Args:
        path: The directory path to save.
    """
    try:
        config = {}
        if CONFIG_FILE.exists():
            with open(CONFIG_FILE, 'r') as f:
                config = json.load(f)
        
        config["last_path"] = path
        
        with open(CONFIG_FILE, 'w') as f:
            json.dump(config, f, indent=2)
    except IOError:
        pass