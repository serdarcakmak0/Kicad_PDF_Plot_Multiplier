# KiCad PDF Plot Multiplier

English | [Türkçe](README_TR.md)

A desktop utility for tiling a single KiCad PCB PDF plot onto an A4 page at true 1:1 vector scale for toner-transfer PCB etching. Automatically detects and crops the board bounds so you do not have to crop the PDF manually.

![Preview](docs/screenshot.png)

## What it does

- Auto-detects and crops the rectangular board area from a KiCad PDF plot (adjustable padding).
- Tiles copies onto A4 (portrait or landscape) while keeping 1:1 physical scale and vector output.
- Controls for rows/columns (with auto-fit), margins, X/Y gaps, centering, board rotation (0° / 90° / 180° / 270°), horizontal mirror, and optional cut marks.
- Drag-and-drop file loading and live A4 preview.
- English and Turkish UI switcher.

## Download (Windows)

Prebuilt Windows binaries are available under **Releases** (no Python required, 64-bit Windows 10/11):

- **Fast Folder (`PCB_Multiplier_v1.0_Windows_FastFolder.zip`)**: Extract and run `PCB_Multiplier\PCB_Multiplier.exe`. Starts in ~1 second.
- **Single File (`PCB_Multiplier_v1.0_Portable_SingleFile.exe`)**: Standalone executable. Takes a few seconds to unpack on launch.

*Note: Since the binary is unsigned, Windows SmartScreen may warn on first run (More info -> Run anyway).*

## Run from source

Requires Python 3.10+.

```bash
pip install -r requirements.txt
python mainwindow.py
```

To open in Qt Creator, open `pyproject.toml`. To rebuild the Windows folder executable, run `build_exe.bat`.
