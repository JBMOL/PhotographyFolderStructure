from pathlib import Path
from constants import MONTHS, SUBFOLDERS


def build_paths(base_path, date):
    base_path = Path(base_path)
    year_path = base_path / date.strftime("%Y")
    month_path = year_path / MONTHS[date.month]
    day_path = month_path / date.strftime("%d_%B_%Y")
    return year_path, month_path, day_path


def create_folder_structure(base_path, date):
    year_path, month_path, day_path = build_paths(base_path, date)

    folders = [
        year_path,
        month_path,
        day_path,
        *(day_path / folder_name for folder_name in SUBFOLDERS),
    ]

    for folder in folders:
        folder.mkdir(parents=True, exist_ok=True)

    return day_path