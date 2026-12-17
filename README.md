🇬🇧 **English** | 🇹🇷 [Türkçe (README_TR.md)](README_TR.md)

<p align="center">
  <img src="app_icon.png" alt="KiCad PCB PDF Multiplier Logo" width="112" />
</p>

<h1 align="center">KiCad PCB PDF Multiplier — Toner Transfer Layout Tool</h1>

<p align="center">
  Automatically crop and tile single-board KiCad (or any EDA) PCB PDF plots onto an A4 sheet while strictly preserving <b>100% vector quality and true 1:1 physical scale</b>.
</p>

![KiCad PDF Plot Multiplier Preview](docs/screenshot.png)

---

## 🎯 Why Does This Tool Exist?

When prototyping PCBs at home using **toner transfer** (glossy transfer paper + laminator/iron) or **UV photoresist exposure** (transparency film), KiCad plots a single small board onto a full A4 PDF page surrounded by empty whitespace.

- Printing a full sheet for one small board wastes expensive toner-transfer paper or UV film.
- Manually cropping and duplicating boards in image editors rasterizes crisp vector traces and frequently introduces accidental scaling errors (`96%` / "Fit to page" drift) that ruin fine-pitch IC pads and header pin spacing (`2.54 mm` / `1.27 mm` / `0.5 mm`).

**KiCad PCB PDF Multiplier** solves this in seconds: drop your exported PDF into the window, let the hybrid vector+pixel engine auto-crop the exact circuit bounds, auto-fit or customize your A4 grid, and export a **100% vector, 1:1 physical scale** multi-board PDF ready for printing.

---

## ✨ Key Features

- **Hybrid Pixel + Vector Auto-Crop:** Automatically strips empty A4 page margins around your PCB artwork using high-precision vector drawing/text inspection combined with high-DPI pixel verification, plus adjustable **Crop Padding (`mm`)**.
- **Strict 100% `1:1` Vector Scale Preservation:** Powered by PyMuPDF vector page clipping (`show_pdf_page`) — zero rasterization, zero resolution loss, and zero physical dimension drift.
- **Interactive Live A4 Preview & Smart Auto-Fit:**
  - Switch between **A4 Portrait (`210 × 297 mm`)** and **A4 Landscape (`297 × 210 mm`)**.
  - One-click **Auto-Fit Max Copies** calculates the maximum grid for your chosen page margin and X/Y gaps, with instant visual overflow warnings if manual counts exceed usable paper bounds.
  - **Center Grid on Page** toggle — keep centered for balanced sheets, or uncheck to pack copies at the top-left so you can cut off and reuse the remaining blank transfer paper.
- **4-Way Board Rotation (`0° / 90° / 180° / 270°`):** Quickly cycle orientations (`↻ Rotate Board 90°`) with automatic hints whenever rotating by `90°` fits more copies onto the same A4 sheet.
- **Toner Transfer Essentials:**
  - **Horizontal Mirror:** Vector-level horizontal mirroring (`CTM` transform) for top-copper (`F.Cu`) toner transfer layers.
  - **Optional Cut Guide Lines:** Hairline dashed scissor/guillotine guides placed cleanly between tiled boards.
- **Live Bilingual UI (`🇬🇧 English` / `🇹🇷 Türkçe`):** Starts in English by default with an instant in-app `EN` / `TR` language switcher that updates every control, preview badge, and dialog on the fly without losing your loaded board.
- **Low-CPU Cyberpunk / Vaporwave Dark-Glass UI:** Eye-friendly frosted dark-glass control cards over a smooth, real-time procedural **Neon Lava-Lamp** backdrop (`NumPy`, `<3 ms/frame`, toggleable anytime with one click) paired with a crisp pure-white A4 sheet for accurate copper trace inspection.
- **Drag & Drop Anywhere:** Drop `.pdf` vector plots (or `.png`, `.jpg`, `.jpeg`, `.bmp` images) anywhere onto the application window.

---

## 🚀 Running from Source (Python)

Requirements: **Python 3.10+**

```powershell
# 1. Clone the repository
git clone https://github.com/serdarcakmak0/Kicad_PDF_Plot_Multiplier.git
cd Kicad_PDF_Plot_Multiplier

# 2. Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch the application
python mainwindow.py
```

> **🖨️ Printing Tip:** When printing the exported PDF from your PDF viewer, always select **Actual Size / Scale: 100%** (never *"Fit to Printable Area"*).

---

## 🛠️ Opening in Qt Creator

This project is structured as a native **Qt Creator (PySide6)** project:

1. Open **Qt Creator** and open [`pyproject.toml`](pyproject.toml) as the project file.
2. [`form.ui`](form.ui) uses 100% standard Qt Widgets and opens directly in **Qt Designer** for visual layout editing (with English defaults).
3. Whenever `form.ui` is modified, launching `mainwindow.py` automatically recompiles `ui_form.py` via `pyside6-uic` if present in your environment, or you can run `pyside6-project build`.

---

## 📦 Standalone Windows Executable (`--onedir`)

### Download Ready-to-Run Release
Check the [**GitHub Releases**](https://github.com/serdarcakmak0/Kicad_PDF_Plot_Multiplier/releases) page to download the pre-built Windows package and run `PCB_Multiplier.exe` directly without installing Python.

### Build From Source (`build_exe.bat`)
Single-file (`--onefile`) PyInstaller bundles unpack ~120 MB to `%TEMP%` on every launch, causing slow startup. This project uses a trimmed **`--onedir`** build that launches in **under 1 second**:

```powershell
# Install PyInstaller in your active virtual environment (if not installed)
pip install pyinstaller

# Build the optimized standalone Windows package
build_exe.bat
```

The standalone executable will be generated at:
`dist\PCB_Multiplier\PCB_Multiplier.exe`

---

## 📁 Project Structure

| File | Purpose |
| :--- | :--- |
| `mainwindow.py` | Main window controller, live UI bindings, drag-and-drop & PDF export flow |
| `pcb_engine.py` | Hybrid pixel+vector auto-crop engine, A4 grid math, and 1:1 vector PDF tiler |
| `preview_widget.py` | Interactive scaled A4 preview canvas, overflow indicators & cut-mark renderer |
| `i18n.py` | English (`en`) and Turkish (`tr`) PCB/EDA translation dictionary & formatter |
| `lava_background.py` | Low-CPU NumPy procedural Cyberpunk/Vaporwave neon lava-lamp backdrop |
| `cyber_theme.py` | Eye-friendly frosted dark-glass Cyberpunk/Vaporwave Qt stylesheet (QSS) |
| `form.ui` / `ui_form.py` | Qt Designer UI layout definition and compiled PySide6 UI class |
| `pyproject.toml` | Qt Creator / `pyside6-project` project manifest |
| `build_exe.bat` | Fast `--onedir` PyInstaller Windows build & slimming script |
| `README_TR.md` | Full Turkish documentation ([Türkçe Dokümantasyon](README_TR.md)) |
