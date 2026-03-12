from pathlib import Path

DEFAULT_PATH = Path.home() / "Documents"

if not DEFAULT_PATH.exists():
    DEFAULT_PATH = Path.home()

MONTHS = {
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

SUBFOLDERS = ("ARW", "JPG", "MP4")