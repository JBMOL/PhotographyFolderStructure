from pathlib import Path
from datetime import date, datetime
from typing import Tuple
import os

from constants import MONTHS, SUBFOLDERS


class FolderCreationError(Exception):
    """Base exception for folder creation errors."""
    pass


class InvalidDirectoryError(FolderCreationError):
    """Raised when the base directory is invalid or inaccessible."""
    pass


class PermissionError(FolderCreationError):
    """Raised when there are insufficient permissions to create folders."""
    pass


def validate_base_directory(base_path: str) -> None:
    """
    Validate that the base directory exists and is writable.
    
    Args:
        base_path: The base directory path to validate.
    
    Raises:
        InvalidDirectoryError: If directory doesn't exist.
        PermissionError: If directory is not writable.
    """
    path = Path(base_path)
    
    if not path.exists():
        raise InvalidDirectoryError(f"Directory does not exist: {base_path}")
    
    if not path.is_dir():
        raise InvalidDirectoryError(f"Path is not a directory: {base_path}")
    
    if not os.access(path, os.W_OK):
        raise PermissionError(f"No write permissions for directory: {base_path}")


def validate_date(date_obj: date) -> None:
    """
    Validate that the provided date is valid.
    
    Args:
        date_obj: The date object to validate.
    
    Raises:
        ValueError: If the date is invalid.
    """
    # Date validation can be extended with additional checks if needed
    if date_obj.year < 1900:
        raise ValueError(f"Date year must be 1900 or later: {date_obj}")



def build_paths(base_path: str, date_obj: date) -> Tuple[Path, Path, Path]:
    """
    Build the year, month, and day directory paths.
    
    Args:
        base_path: The base directory path.
        date_obj: The date object to use for path structure.
    
    Returns:
        A tuple containing (year_path, month_path, day_path).
    """
    base_path_obj = Path(base_path)
    year_path = base_path_obj / date_obj.strftime("%Y")
    month_path = year_path / MONTHS[date_obj.month]
    day_path = month_path / date_obj.strftime("%d_%B_%Y")
    return year_path, month_path, day_path


def create_folder_structure(base_path: str, date_obj: date) -> Path:
    """
    Create a complete folder structure for the given date.
    
    The structure created is:
    BaseDirectory/YYYY/MM_MonthName/DD_MonthName_YYYY/[ARW, JPG, MP4]
    
    Args:
        base_path: The base directory where the structure will be created.
        date_obj: The date object to use for folder naming.
    
    Returns:
        The path to the created day directory.
    
    Raises:
        InvalidDirectoryError: If the base directory is invalid.
        PermissionError: If there are no write permissions.
        ValueError: If the date is invalid.
    """
    # Validate inputs
    validate_base_directory(base_path)
    validate_date(date_obj)
    
    # Build paths
    year_path, month_path, day_path = build_paths(base_path, date_obj)
    
    # Create all required folders
    folders = [
        year_path,
        month_path,
        day_path,
        *(day_path / folder_name for folder_name in SUBFOLDERS),
    ]
    
    try:
        for folder in folders:
            folder.mkdir(parents=True, exist_ok=True)
    except PermissionError as e:
        raise PermissionError(f"Failed to create folders due to permission error: {e}")
    except OSError as e:
        raise FolderCreationError(f"Failed to create folders: {e}")
    
    return day_path