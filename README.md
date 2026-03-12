# Photography Folder Structure Creator

A lightweight PyQt tool to generate a consistent folder structure for photography workflows.

The application allows the user to select a base directory and a date. Based on this information, it automatically creates a structured hierarchy of folders to organize photos and videos.

---

## Features

- Date-based folder structure generation
- Automatic creation of year, month and day directories
- Automatic creation of media subfolders:
  - ARW
  - JPG
  - MP4

---

## Folder Structure

The tool generates the following directory structure:
```text
BaseDirectory/
    ── YEAR
        ── MONTH
            ── DAY
                ── ARW
                ── JPG
                ── MP4
```

Example:
```text
C:\Users\username\
    ── 2026
        ── 04_April
            ── 22_April_2026
                ── ARW
                ── JPG
                ── MP4
```

---

## Interface

The interface allows the user to:

1. Select a base directory
2. Choose a date
3. Create the folders with a single click

---

## Use Case

This tool was created to simplify a photography workflow by automatically generating a consistent folder structure when importing media from a camera.

It helps organize:

- RAW photos (ARW)
- Processed images (JPG)
- Videos (MP4)

This avoids repetitive manual folder creation and keeps projects organized by date.

---

## Default Path

By default the application opens in the user's Documents directory:

```python
DEFAULT_PATH = Path.home() / "Documents"
```

This can be modified in `constants.py` if a different default directory is preferred.

---