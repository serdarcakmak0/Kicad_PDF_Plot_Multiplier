# This Python file uses the following encoding: utf-8
"""
Eye-friendly Cyberpunk / Vaporwave Qt Stylesheet (QSS) definitions
for PCB PDF Multiplier.

Designed to pair with LavaLampBackground:
- Transparent central canvas so the procedural neon lava-lamp shines through
- Translucent dark-glass control cards on the left panel for effortless legibility
- Lighter framed glass viewport on grpPreview so lava blobs glow vividly around A4 paper
- Explicit dark-synth dropdowns & inputs (#16102b bg / #eef2ff text) preventing white-on-white
"""

from __future__ import annotations

CYBER_VAPORWAVE_QSS: str = """
/* --- Root Window & Transparent Containers --- */
QMainWindow {
    background-color: #0b0718;
    color: #eef2ff;
}

QWidget#centralwidget,
QWidget#leftPanel {
    background: transparent;
}

QFrame#previewContainer {
    background: transparent;
    border: none;
}

/* --- MenuBar & StatusBar --- */
QMenuBar {
    background-color: rgba(11, 7, 24, 215);
    color: #cbd5e1;
    border-bottom: 1px solid rgba(139, 92, 246, 75);
}

QMenuBar::item:selected {
    background-color: rgba(124, 58, 237, 110);
    color: #ffffff;
}

QStatusBar {
    background-color: rgba(10, 7, 22, 225);
    color: #a5f3fc;
    border-top: 1px solid rgba(6, 182, 212, 95);
    font-size: 12px;
}

QStatusBar QLabel {
    color: #a5f3fc;
    background: transparent;
}

/* --- Frosted Dark-Glass Control Cards (QGroupBox) --- */
QGroupBox {
    background-color: rgba(14, 10, 28, 205);
    border: 1px solid rgba(139, 92, 246, 115);
    border-radius: 10px;
    margin-top: 9px;
    padding-top: 10px;
    padding-left: 6px;
    padding-right: 6px;
    padding-bottom: 6px;
    color: #eef2ff;
    font-weight: 600;
}

/* Lighter glass tint on preview viewport so lava-lamp blobs glow vividly around A4 paper */
QGroupBox#grpPreview {
    background-color: rgba(12, 8, 25, 78);
    border: 1px solid rgba(6, 182, 212, 115);
}

QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top left;
    left: 12px;
    top: 0px;
    padding: 0px 6px;
    color: #67e8f9;
    background-color: rgba(14, 10, 28, 235);
    border: 1px solid rgba(6, 182, 212, 85);
    border-radius: 4px;
    font-weight: 700;
}

/* --- Labels --- */
QLabel {
    color: #e2e8f0;
    background: transparent;
}

QLabel#lblFileName {
    color: #e0e7ff;
    font-weight: 500;
}

QLabel#lblCircuitSize {
    color: #c4b5fd;
    font-size: 11px;
}

QLabel#lblPreviewHint {
    color: #cbd5e1;
    background-color: rgba(12, 8, 26, 175);
    border: 1px solid rgba(139, 92, 246, 75);
    border-radius: 6px;
    padding: 4px 10px;
    font-size: 11px;
}

QLabel#lblStatusSummary {
    color: #cbd5e1;
    background-color: rgba(14, 10, 28, 215);
    border: 1px solid rgba(139, 92, 246, 110);
    border-radius: 7px;
    padding: 5px 8px;
    font-weight: 600;
}

/* --- Drag & Drop Zone --- */
QFrame#dropZoneFrame {
    border: 2px dashed rgba(6, 182, 212, 165);
    border-radius: 8px;
    background-color: rgba(124, 58, 237, 30);
}

QFrame#dropZoneFrame:hover {
    border: 2px dashed #22d3ee;
    background-color: rgba(6, 182, 212, 46);
}

/* --- Sleek Dark-Synth SpinBoxes & ComboBoxes --- */
QSpinBox,
QDoubleSpinBox,
QComboBox {
    background-color: #16102b;
    color: #eef2ff;
    border: 1px solid rgba(139, 92, 246, 145);
    border-radius: 6px;
    padding: 3px 8px;
    min-height: 22px;
    selection-background-color: #7c3aed;
    selection-color: #ffffff;
}

QSpinBox:hover,
QDoubleSpinBox:hover,
QComboBox:hover {
    border: 1px solid #22d3ee;
    background-color: #1c1436;
}

QSpinBox:focus,
QDoubleSpinBox:focus,
QComboBox:focus {
    border: 1px solid #00f0ff;
    background-color: #1e153b;
}

QSpinBox:disabled,
QDoubleSpinBox:disabled,
QComboBox:disabled {
    background-color: rgba(20, 15, 36, 140);
    color: rgba(148, 163, 184, 130);
    border: 1px solid rgba(100, 116, 139, 75);
}

QSpinBox::up-button,
QDoubleSpinBox::up-button {
    subcontrol-origin: border;
    subcontrol-position: top right;
    width: 20px;
    background-color: rgba(139, 92, 246, 48);
    border-left: 1px solid rgba(139, 92, 246, 115);
    border-top-right-radius: 5px;
}

QSpinBox::down-button,
QDoubleSpinBox::down-button {
    subcontrol-origin: border;
    subcontrol-position: bottom right;
    width: 20px;
    background-color: rgba(139, 92, 246, 48);
    border-left: 1px solid rgba(139, 92, 246, 115);
    border-top: 1px solid rgba(139, 92, 246, 85);
    border-bottom-right-radius: 5px;
}

QSpinBox::up-button:hover,
QDoubleSpinBox::up-button:hover,
QSpinBox::down-button:hover,
QDoubleSpinBox::down-button:hover {
    background-color: rgba(6, 182, 212, 95);
}

QSpinBox::up-arrow,
QDoubleSpinBox::up-arrow {
    width: 8px;
    height: 5px;
    background: qconicalgradient(
        cx: 0.5, cy: 0.15, angle: 225,
        stop: 0 #67e8f9, stop: 0.25 #67e8f9,
        stop: 0.26 transparent, stop: 1 transparent
    );
}

QSpinBox::down-arrow,
QDoubleSpinBox::down-arrow {
    width: 8px;
    height: 5px;
    background: qconicalgradient(
        cx: 0.5, cy: 0.85, angle: 45,
        stop: 0 #67e8f9, stop: 0.25 #67e8f9,
        stop: 0.26 transparent, stop: 1 transparent
    );
}

QSpinBox::up-arrow:disabled,
QDoubleSpinBox::up-arrow:disabled {
    background: qconicalgradient(
        cx: 0.5, cy: 0.15, angle: 225,
        stop: 0 rgba(148, 163, 184, 110), stop: 0.25 rgba(148, 163, 184, 110),
        stop: 0.26 transparent, stop: 1 transparent
    );
}

QSpinBox::down-arrow:disabled,
QDoubleSpinBox::down-arrow:disabled {
    background: qconicalgradient(
        cx: 0.5, cy: 0.85, angle: 45,
        stop: 0 rgba(148, 163, 184, 110), stop: 0.25 rgba(148, 163, 184, 110),
        stop: 0.26 transparent, stop: 1 transparent
    );
}

QComboBox::drop-down {
    subcontrol-origin: border;
    subcontrol-position: top right;
    width: 24px;
    background-color: rgba(139, 92, 246, 48);
    border-left: 1px solid rgba(139, 92, 246, 115);
    border-top-right-radius: 5px;
    border-bottom-right-radius: 5px;
}

QComboBox::drop-down:hover {
    background-color: rgba(6, 182, 212, 95);
}

QComboBox::down-arrow {
    width: 9px;
    height: 6px;
    background: qconicalgradient(
        cx: 0.5, cy: 0.85, angle: 45,
        stop: 0 #67e8f9, stop: 0.25 #67e8f9,
        stop: 0.26 transparent, stop: 1 transparent
    );
}

/* Explicit dark dropdown popup view so Windows palette never causes white-on-white */
QComboBox QAbstractItemView {
    background-color: #16102b;
    color: #eef2ff;
    border: 1px solid #22d3ee;
    selection-background-color: #7c3aed;
    selection-color: #ffffff;
    outline: 0px;
    padding: 2px;
}

QComboBox QAbstractItemView::item {
    min-height: 24px;
    padding: 3px 8px;
    color: #eef2ff;
    background-color: #16102b;
}

QComboBox QAbstractItemView::item:selected,
QComboBox QAbstractItemView::item:hover {
    background-color: #7c3aed;
    color: #ffffff;
}

/* --- Custom Neon CheckBoxes --- */
QCheckBox {
    color: #e2e8f0;
    spacing: 8px;
    background: transparent;
    padding: 1px 0px;
}

QCheckBox:hover {
    color: #ffffff;
}

QCheckBox::indicator {
    width: 15px;
    height: 15px;
    border-radius: 4px;
    border: 1px solid rgba(139, 92, 246, 185);
    background-color: #140e26;
}

QCheckBox::indicator:hover {
    border: 1px solid #22d3ee;
    background-color: #1c1436;
}

QCheckBox::indicator:checked {
    background-color: qlineargradient(
        x1: 0, y1: 0, x2: 1, y2: 1,
        stop: 0 #06b6d4,
        stop: 0.55 #8b5cf6,
        stop: 1 #ec4899
    );
    border: 1px solid #a5f3fc;
}

QCheckBox::indicator:disabled {
    background-color: rgba(20, 15, 36, 120);
    border: 1px solid rgba(100, 116, 139, 90);
}

/* --- Neon-Accented Tactile PushButtons --- */
QPushButton {
    background-color: qlineargradient(
        x1: 0, y1: 0, x2: 1, y2: 0,
        stop: 0 rgba(29, 20, 56, 235),
        stop: 1 rgba(39, 23, 71, 235)
    );
    color: #eef2ff;
    border: 1px solid rgba(139, 92, 246, 155);
    border-radius: 6px;
    padding: 4px 12px;
    font-weight: 600;
}

QPushButton:hover:enabled {
    background-color: qlineargradient(
        x1: 0, y1: 0, x2: 1, y2: 0,
        stop: 0 rgba(48, 29, 92, 245),
        stop: 1 rgba(20, 62, 88, 245)
    );
    border: 1px solid #22d3ee;
    color: #67e8f9;
}

QPushButton:pressed:enabled {
    background-color: rgba(124, 58, 237, 165);
    border: 1px solid #f472b6;
    color: #ffffff;
}

QPushButton:disabled {
    background-color: rgba(24, 18, 42, 165);
    color: rgba(148, 163, 184, 125);
    border: 1px solid rgba(100, 116, 139, 75);
}

/* Tactile Quick-Rotate 90 Button */
QPushButton#btnRotate90 {
    background-color: qlineargradient(
        x1: 0, y1: 0, x2: 1, y2: 0,
        stop: 0 rgba(16, 44, 68, 235),
        stop: 1 rgba(54, 22, 78, 235)
    );
    border: 1px solid rgba(6, 182, 212, 185);
    color: #67e8f9;
    font-weight: 700;
}

QPushButton#btnRotate90:hover:enabled {
    background-color: qlineargradient(
        x1: 0, y1: 0, x2: 1, y2: 0,
        stop: 0 rgba(14, 74, 108, 248),
        stop: 1 rgba(92, 28, 118, 248)
    );
    border: 1px solid #a5f3fc;
    color: #ffffff;
}

/* Auto-Fit Button */
QPushButton#btnAutoFit {
    background-color: qlineargradient(
        x1: 0, y1: 0, x2: 1, y2: 0,
        stop: 0 rgba(46, 22, 84, 235),
        stop: 1 rgba(24, 42, 78, 235)
    );
    border: 1px solid rgba(168, 85, 247, 175);
    color: #e9d5ff;
    font-weight: 700;
}

QPushButton#btnAutoFit:hover:enabled {
    background-color: qlineargradient(
        x1: 0, y1: 0, x2: 1, y2: 0,
        stop: 0 rgba(76, 29, 135, 248),
        stop: 1 rgba(18, 74, 110, 248)
    );
    border: 1px solid #22d3ee;
    color: #67e8f9;
}

/* Primary Gradient CTA: Export PDF */
QPushButton#btnExportPdf {
    background-color: qlineargradient(
        x1: 0, y1: 0, x2: 1, y2: 0,
        stop: 0 #6d28d9,
        stop: 0.52 #db2777,
        stop: 1 #0891b2
    );
    color: #ffffff;
    font-weight: 700;
    font-size: 13px;
    border: 1px solid rgba(103, 232, 249, 185);
    border-radius: 8px;
    padding: 6px 14px;
}

QPushButton#btnExportPdf:hover:enabled {
    background-color: qlineargradient(
        x1: 0, y1: 0, x2: 1, y2: 0,
        stop: 0 #7c3aed,
        stop: 0.52 #ec4899,
        stop: 1 #06b6d4
    );
    border: 1px solid #cffafe;
    color: #ffffff;
}

QPushButton#btnExportPdf:pressed:enabled {
    background-color: qlineargradient(
        x1: 0, y1: 0, x2: 1, y2: 0,
        stop: 0 #5b21b6,
        stop: 0.52 #be185d,
        stop: 1 #0e7490
    );
    border: 1px solid #f472b6;
}

QPushButton#btnExportPdf:disabled {
    background-color: rgba(26, 20, 44, 175);
    color: rgba(148, 163, 184, 125);
    border: 1px solid rgba(100, 116, 139, 75);
}

/* --- Dialogs, MessageBoxes & ToolTips --- */
QDialog,
QMessageBox {
    background-color: #130d24;
    color: #eef2ff;
}

QToolTip {
    background-color: #16102b;
    color: #eef2ff;
    border: 1px solid #22d3ee;
    border-radius: 4px;
    padding: 4px 6px;
}
"""

SUMMARY_OK_QSS: str = (
    "color: #67e8f9; "
    "background-color: rgba(6, 182, 212, 32); "
    "font-weight: 700; "
    "padding: 5px 8px; "
    "border: 1px solid rgba(45, 212, 191, 165); "
    "border-radius: 7px;"
)

SUMMARY_WARN_QSS: str = (
    "color: #fda4af; "
    "background-color: rgba(244, 63, 94, 38); "
    "font-weight: 700; "
    "padding: 5px 8px; "
    "border: 1px solid rgba(251, 113, 133, 185); "
    "border-radius: 7px;"
)
