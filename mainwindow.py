# This Python file uses the following encoding: utf-8
"""
MainWindow controller for KiCad PCB PDF Multiplier.
Connects Qt Creator's form.ui (Ui_MainWindow) with PcbDocument, A4PreviewWidget,
live English/Turkish i18n, and the procedural Cyberpunk/Vaporwave LavaLampBackground.
"""

from __future__ import annotations

import ctypes
import os
from pathlib import Path
import subprocess
import sys
from typing import Optional

APP_USER_MODEL_ID = "scakm.pcb.pdf.multiplier.1.0"


def resource_path(rel_name: str) -> Path:
    """Resolves asset paths in both Python/Qt Creator source mode and PyInstaller --onedir/--onefile."""
    base_dir = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    return base_dir / rel_name


def configure_windows_app_id() -> None:
    """Sets explicit Win32 AppUserModelID so Windows taskbar uses our custom icon instead of python.exe."""
    if sys.platform == "win32":
        try:
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(APP_USER_MODEL_ID)
        except Exception:
            pass


def _sync_ui_file_if_needed() -> None:
    """Auto-compiles form.ui -> ui_form.py if form.ui was edited in Qt Creator."""
    if getattr(sys, "frozen", False):
        return
    base_dir = Path(__file__).resolve().parent
    ui_path = base_dir / "form.ui"
    py_ui_path = base_dir / "ui_form.py"
    if not ui_path.exists():
        return
    if py_ui_path.exists() and py_ui_path.stat().st_mtime >= ui_path.stat().st_mtime:
        return
    uic_candidates = [
        Path(sys.executable).resolve().parent / "pyside6-uic.exe",
        Path(sys.executable).resolve().parent / "pyside6-uic",
    ]
    for uic in uic_candidates:
        if uic.exists():
            try:
                subprocess.run([str(uic), str(ui_path), "-o", str(py_ui_path)], check=True)
            except Exception:
                pass
            break


configure_windows_app_id()
_sync_ui_file_if_needed()


from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import (
    QDesktopServices,
    QDragEnterEvent,
    QDropEvent,
    QIcon,
    QPainter,
    QPaintEvent,
)
from PySide6.QtWidgets import (
    QApplication,
    QFileDialog,
    QMainWindow,
    QMessageBox,
)

from cyber_theme import CYBER_VAPORWAVE_QSS, SUMMARY_OK_QSS, SUMMARY_WARN_QSS
from i18n import DEFAULT_LANG, SUPPORTED_LANGS, tr
from lava_background import LavaLampBackground
from pcb_engine import GridConfig, PcbDocument, PlacementResult, pt_to_mm
from preview_widget import A4PreviewWidget, extract_valid_file_from_mime
from ui_form import Ui_MainWindow


def load_app_icon() -> QIcon:
    """Loads the multi-resolution app_icon.ico (or app_icon.png fallback)."""
    for candidate in ("app_icon.ico", "app_icon.png"):
        icon_file = resource_path(candidate)
        if icon_file.exists():
            icon = QIcon(str(icon_file))
            if not icon.isNull():
                return icon
    return QIcon()


class MainWindow(QMainWindow):
    ROTATION_ANGLES = (0, 90, 180, 270)
    LANG_BY_INDEX = ("en", "tr")

    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setAcceptDrops(True)

        app_icon = load_app_icon()
        if not app_icon.isNull():
            self.setWindowIcon(app_icon)
            app_inst = QApplication.instance()
            if isinstance(app_inst, QApplication) and app_inst.windowIcon().isNull():
                app_inst.setWindowIcon(app_icon)

        self._lang: str = DEFAULT_LANG
        self.pcb_doc: Optional[PcbDocument] = None
        self._last_clip_key: Optional[tuple] = None
        self._last_dir: str = str(Path.home() / "Desktop")
        self._auto_fit_active: bool = False

        # Keep container frames translucent so the procedural lava-lamp shines behind glass cards & A4 sheet
        self.ui.centralwidget.setAutoFillBackground(False)
        self.ui.leftPanel.setAutoFillBackground(False)
        self.ui.previewContainer.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.ui.previewContainer.setAutoFillBackground(False)

        # Real-time procedural neon cyberpunk/vaporwave lava-lamp backdrop
        self.lava_bg = LavaLampBackground(self)
        self._lava_bg = self.lava_bg
        self.lava_bg.set_animated(self.ui.chkLavaAnim.isChecked())

        # Insert live A4 preview canvas into form.ui's previewContainer
        self.preview_widget = A4PreviewWidget(self.ui.previewContainer)
        self.ui.previewContainerLayout.addWidget(self.preview_widget)

        self._apply_styles()
        self._connect_signals()
        self.retranslate_all()

    def _apply_styles(self) -> None:
        self.setStyleSheet(CYBER_VAPORWAVE_QSS)

    def paintEvent(self, event: QPaintEvent) -> None:
        painter = QPainter(self)
        self.lava_bg.paint(painter, self.rect())
        painter.end()

    def _connect_signals(self) -> None:
        self.ui.comboLanguage.currentIndexChanged.connect(self.on_language_changed)
        self.ui.btnSelectFile.clicked.connect(self.on_select_file_clicked)
        self.ui.btnRotate90.clicked.connect(self.on_rotate_90_clicked)
        self.ui.btnAutoFit.clicked.connect(self.on_auto_fit_clicked)
        self.ui.btnExportPdf.clicked.connect(self.on_export_pdf_clicked)
        self.preview_widget.fileDropped.connect(self.load_pcb_file)

        # Live preview triggers for every control
        self.ui.chkAutoCrop.toggled.connect(self.on_crop_settings_changed)
        self.ui.spinCropPadding.valueChanged.connect(self.on_crop_settings_changed)

        self.ui.comboOrientation.currentIndexChanged.connect(self.on_orientation_or_rotation_changed)
        self.ui.comboCircuitRotation.currentIndexChanged.connect(self.on_orientation_or_rotation_changed)
        self.ui.spinCols.valueChanged.connect(self.on_manual_grid_count_changed)
        self.ui.spinRows.valueChanged.connect(self.on_manual_grid_count_changed)
        self.ui.spinMargin.valueChanged.connect(self.refresh_preview)
        self.ui.spinGapX.valueChanged.connect(self.refresh_preview)
        self.ui.spinGapY.valueChanged.connect(self.refresh_preview)
        self.ui.chkCenterOnPage.toggled.connect(self.refresh_preview)

        self.ui.chkMirror.toggled.connect(self.refresh_preview)
        self.ui.chkCutMarks.toggled.connect(self.refresh_preview)
        self.ui.chkLavaAnim.toggled.connect(self.on_lava_anim_toggled)

    # --- Live Language Switching (EN / TR) ---
    def current_language(self) -> str:
        return self._lang

    def set_language(self, lang: str) -> None:
        norm = lang if lang in SUPPORTED_LANGS else DEFAULT_LANG
        target_idx = 1 if norm == "tr" else 0
        if self.ui.comboLanguage.currentIndex() != target_idx:
            self.ui.comboLanguage.setCurrentIndex(target_idx)
        elif self._lang != norm:
            self._lang = norm
            self.retranslate_all()

    def on_language_changed(self, index: int) -> None:
        if 0 <= index < len(self.LANG_BY_INDEX):
            self._lang = self.LANG_BY_INDEX[index]
        else:
            self._lang = DEFAULT_LANG
        self.retranslate_all()

    @staticmethod
    def _esc_amp(text: str) -> str:
        """Escapes '&' as '&&' for Qt widgets (QGroupBox/QCheckBox/QPushButton) that parse mnemonics."""
        return text.replace("&", "&&")

    def retranslate_all(self) -> None:
        lang = self._lang
        self.setWindowTitle(tr(lang, "window_title"))
        self.ui.lblLanguage.setText(tr(lang, "lbl_language"))
        self.statusBar().clearMessage()

        # Group box titles
        self.ui.grpSource.setTitle(self._esc_amp(tr(lang, "grp_source")))
        self.ui.grpCrop.setTitle(self._esc_amp(tr(lang, "grp_crop")))
        self.ui.grpGrid.setTitle(self._esc_amp(tr(lang, "grp_grid")))
        self.ui.grpOptions.setTitle(self._esc_amp(tr(lang, "grp_options")))
        self.ui.grpPreview.setTitle(self._esc_amp(tr(lang, "grp_preview")))

        # Source file section
        self.ui.btnSelectFile.setText(self._esc_amp(tr(lang, "btn_select_file")))
        if self.pcb_doc is None:
            self.ui.lblFileName.setText(tr(lang, "drop_idle"))
        else:
            fname = self.pcb_doc.file_path.name
            page_w_mm = pt_to_mm(self.pcb_doc.page_rect.width)
            page_h_mm = pt_to_mm(self.pcb_doc.page_rect.height)
            self.ui.lblFileName.setText(tr(lang, "drop_loaded", name=fname, w=page_w_mm, h=page_h_mm))

        # Auto-crop section
        self.ui.chkAutoCrop.setText(self._esc_amp(tr(lang, "chk_auto_crop")))
        self.ui.lblCropPadTitle.setText(tr(lang, "lbl_crop_pad"))
        if self.pcb_doc is None:
            self.ui.lblCircuitSize.setText(tr(lang, "circuit_size_none"))

        # Paper & Grid section (preserve ComboBox selection with blockSignals)
        self.ui.lblOrientationTitle.setText(tr(lang, "lbl_paper_orient"))
        orient_idx = self.ui.comboOrientation.currentIndex()
        self.ui.comboOrientation.blockSignals(True)
        self.ui.comboOrientation.setItemText(0, tr(lang, "paper_portrait"))
        self.ui.comboOrientation.setItemText(1, tr(lang, "paper_landscape"))
        self.ui.comboOrientation.setCurrentIndex(orient_idx)
        self.ui.comboOrientation.blockSignals(False)

        self.ui.lblCircuitRotationTitle.setText(tr(lang, "lbl_circuit_rot"))
        rot_idx = self.ui.comboCircuitRotation.currentIndex()
        self.ui.comboCircuitRotation.blockSignals(True)
        self.ui.comboCircuitRotation.setItemText(0, tr(lang, "rot_0"))
        self.ui.comboCircuitRotation.setItemText(1, tr(lang, "rot_90"))
        self.ui.comboCircuitRotation.setItemText(2, tr(lang, "rot_180"))
        self.ui.comboCircuitRotation.setItemText(3, tr(lang, "rot_270"))
        self.ui.comboCircuitRotation.setCurrentIndex(rot_idx)
        self.ui.comboCircuitRotation.blockSignals(False)

        self.ui.btnRotate90.setText(self._esc_amp(tr(lang, "btn_rotate_90")))
        self.ui.btnRotate90.setToolTip(tr(lang, "tip_rotate_90"))
        self.ui.lblColsTitle.setText(tr(lang, "lbl_cols"))
        self.ui.lblRowsTitle.setText(tr(lang, "lbl_rows"))
        self.ui.btnAutoFit.setText(self._esc_amp(tr(lang, "btn_auto_fit")))
        self.ui.lblMarginTitle.setText(tr(lang, "lbl_margin"))
        self.ui.lblGapXTitle.setText(tr(lang, "lbl_gap_x"))
        self.ui.lblGapYTitle.setText(tr(lang, "lbl_gap_y"))
        self.ui.chkCenterOnPage.setText(self._esc_amp(tr(lang, "chk_center")))
        self.ui.chkCenterOnPage.setToolTip(tr(lang, "tip_center"))

        # Toner transfer & UI options section
        self.ui.chkMirror.setText(self._esc_amp(tr(lang, "chk_mirror")))
        self.ui.chkCutMarks.setText(self._esc_amp(tr(lang, "chk_cut_marks")))
        self.ui.chkLavaAnim.setText(self._esc_amp(tr(lang, "chk_lava_anim")))

        # Footer, status & preview canvas
        self.ui.btnExportPdf.setText(self._esc_amp(tr(lang, "btn_export_pdf")))
        self.ui.lblPreviewHint.setText(tr(lang, "lbl_preview_hint"))
        if self.pcb_doc is None:
            self.ui.lblStatusSummary.setText(tr(lang, "summary_empty"))

        self.preview_widget.set_language(lang)
        self.refresh_preview()

    def on_rotate_90_clicked(self) -> None:
        next_idx = (self.ui.comboCircuitRotation.currentIndex() + 1) % len(self.ROTATION_ANGLES)
        self.ui.comboCircuitRotation.setCurrentIndex(next_idx)

    def on_orientation_or_rotation_changed(self) -> None:
        if self.pcb_doc is not None and self._auto_fit_active:
            self.apply_auto_fit(initial_load=True)
        else:
            self.refresh_preview()

    def on_manual_grid_count_changed(self) -> None:
        self._auto_fit_active = False
        self.refresh_preview()

    def on_lava_anim_toggled(self, checked: bool) -> None:
        self.lava_bg.set_animated(checked)

    def _current_rotation_deg(self) -> int:
        idx = self.ui.comboCircuitRotation.currentIndex()
        if 0 <= idx < len(self.ROTATION_ANGLES):
            return self.ROTATION_ANGLES[idx]
        return 0

    def closeEvent(self, event) -> None:
        self.lava_bg.set_animated(False)
        if self.pcb_doc is not None:
            self.pcb_doc.close()
            self.pcb_doc = None
        super().closeEvent(event)

    # --- Window-wide Drag & Drop (works on left dropZoneFrame AND anywhere in window) ---
    def dragEnterEvent(self, event: QDragEnterEvent) -> None:
        if extract_valid_file_from_mime(event.mimeData()):
            event.acceptProposedAction()
        else:
            event.ignore()

    def dropEvent(self, event: QDropEvent) -> None:
        path = extract_valid_file_from_mime(event.mimeData())
        if path:
            event.acceptProposedAction()
            self.load_pcb_file(path)
        else:
            event.ignore()

    # --- File Loading ---
    def on_select_file_clicked(self) -> None:
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            tr(self._lang, "dlg_open_title"),
            self._last_dir,
            tr(self._lang, "dlg_open_filter"),
        )
        if file_path:
            self.load_pcb_file(file_path)

    def load_pcb_file(self, file_path: str) -> None:
        try:
            new_doc = PcbDocument(file_path)
        except Exception as exc:
            QMessageBox.critical(
                self,
                tr(self._lang, "dlg_load_err_title"),
                tr(self._lang, "dlg_load_err_msg", path=file_path, err=str(exc)),
            )
            return

        if self.pcb_doc is not None:
            self.pcb_doc.close()

        self.pcb_doc = new_doc
        self._last_clip_key = None
        self._last_dir = str(Path(file_path).parent)

        fname = Path(file_path).name
        raw_w_mm = pt_to_mm(new_doc.detected_circuit_rect.width)
        raw_h_mm = pt_to_mm(new_doc.detected_circuit_rect.height)
        page_w_mm = pt_to_mm(new_doc.page_rect.width)
        page_h_mm = pt_to_mm(new_doc.page_rect.height)

        self.ui.lblFileName.setText(tr(self._lang, "drop_loaded", name=fname, w=page_w_mm, h=page_h_mm))
        self.ui.btnExportPdf.setEnabled(True)

        # Automatically fit maximum copies on initial load so user sees an ideal starting grid
        self._render_tile_if_needed()
        self.apply_auto_fit(initial_load=True)
        self.statusBar().showMessage(
            tr(self._lang, "status_loaded", name=fname, w=raw_w_mm, h=raw_h_mm),
            6000,
        )

    def _current_config(self) -> GridConfig:
        return GridConfig(
            landscape_page=(self.ui.comboOrientation.currentIndex() == 1),
            cols=self.ui.spinCols.value(),
            rows=self.ui.spinRows.value(),
            margin_mm=self.ui.spinMargin.value(),
            gap_x_mm=self.ui.spinGapX.value(),
            gap_y_mm=self.ui.spinGapY.value(),
            center_on_page=self.ui.chkCenterOnPage.isChecked(),
            auto_crop=self.ui.chkAutoCrop.isChecked(),
            crop_padding_mm=self.ui.spinCropPadding.value(),
            rotation_deg=self._current_rotation_deg(),
            mirror_horizontal=self.ui.chkMirror.isChecked(),
            draw_cut_marks=self.ui.chkCutMarks.isChecked(),
        )

    def _render_tile_if_needed(self) -> None:
        if self.pcb_doc is None:
            return
        cfg = self._current_config()
        self.ui.spinCropPadding.setEnabled(cfg.auto_crop)

        clip_key = (cfg.auto_crop, round(cfg.crop_padding_mm, 2))
        if clip_key == self._last_clip_key:
            return

        clip_rect = self.pcb_doc.get_clip_rect(cfg.auto_crop, cfg.crop_padding_mm)
        # Choose adaptive preview DPI so even large pages stay fast while small PCBs stay razor-sharp
        max_dim_mm = max(pt_to_mm(clip_rect.width), pt_to_mm(clip_rect.height))
        preview_dpi = 260 if max_dim_mm < 120 else 150
        pix = self.pcb_doc.render_tile_pixmap(clip_rect, dpi=preview_dpi)
        self.preview_widget.set_base_tile_image(pix.width, pix.height, pix.samples, pix.stride)
        self._last_clip_key = clip_key

    def on_crop_settings_changed(self) -> None:
        self._render_tile_if_needed()
        self.refresh_preview()

    def on_auto_fit_clicked(self) -> None:
        self.apply_auto_fit(initial_load=False)

    def apply_auto_fit(self, initial_load: bool = False) -> None:
        if self.pcb_doc is None:
            if not initial_load:
                QMessageBox.information(
                    self,
                    tr(self._lang, "dlg_info_title"),
                    tr(self._lang, "dlg_load_first"),
                )
            return

        cfg = self._current_config()
        placement = self.pcb_doc.compute_placement(cfg)
        fit_c = max(1, placement.max_fit_cols)
        fit_r = max(1, placement.max_fit_rows)

        self._auto_fit_active = True
        self.ui.spinCols.blockSignals(True)
        self.ui.spinRows.blockSignals(True)
        self.ui.spinCols.setValue(fit_c)
        self.ui.spinRows.setValue(fit_r)
        self.ui.spinCols.blockSignals(False)
        self.ui.spinRows.blockSignals(False)

        self.refresh_preview()

        cur_total = placement.max_fit_cols * placement.max_fit_rows
        alt_total = placement.alt_rot_fit_cols * placement.alt_rot_fit_rows
        if alt_total > cur_total:
            self.statusBar().showMessage(
                tr(self._lang, "status_rot_tip", cur=cur_total, alt=alt_total),
                8000,
            )
        elif not initial_load:
            self.statusBar().showMessage(
                tr(self._lang, "status_autofit_done", cols=fit_c, rows=fit_r, total=fit_c * fit_r),
                5000,
            )

    def refresh_preview(self) -> None:
        cfg = self._current_config()
        self.ui.spinCropPadding.setEnabled(cfg.auto_crop)
        if self.pcb_doc is None:
            self.preview_widget.update_state(None, cfg)
            return

        placement = self.pcb_doc.compute_placement(cfg)
        self._update_labels(placement, cfg)
        self.preview_widget.update_state(placement, cfg)

    def _update_labels(self, placement: PlacementResult, cfg: GridConfig) -> None:
        assert self.pcb_doc is not None
        raw_w = pt_to_mm(self.pcb_doc.detected_circuit_rect.width)
        raw_h = pt_to_mm(self.pcb_doc.detected_circuit_rect.height)
        tile_w = placement.tile_width_mm
        tile_h = placement.tile_height_mm

        if cfg.auto_crop:
            self.ui.lblCircuitSize.setText(
                tr(
                    self._lang,
                    "circuit_size_cropped",
                    raw_w=raw_w,
                    raw_h=raw_h,
                    rot=cfg.rotation_deg,
                    tw=tile_w,
                    th=tile_h,
                )
            )
        else:
            self.ui.lblCircuitSize.setText(
                tr(self._lang, "circuit_size_full", tw=tile_w, th=tile_h)
            )

        if placement.any_overflow:
            self.ui.lblStatusSummary.setStyleSheet(SUMMARY_WARN_QSS)
            self.ui.lblStatusSummary.setText(
                tr(
                    self._lang,
                    "summary_overflow",
                    cols=cfg.cols,
                    rows=cfg.rows,
                    max_c=placement.max_fit_cols,
                    max_r=placement.max_fit_rows,
                )
            )
        else:
            alt_total = placement.alt_rot_fit_cols * placement.alt_rot_fit_rows
            cur_total = placement.total_copies
            tip_txt = ""
            if alt_total > placement.max_fit_cols * placement.max_fit_rows and alt_total > cur_total:
                tip_txt = tr(self._lang, "summary_rot_tip", alt_total=alt_total)
            self.ui.lblStatusSummary.setStyleSheet(SUMMARY_OK_QSS)
            self.ui.lblStatusSummary.setText(
                tr(
                    self._lang,
                    "summary_ok",
                    total=cur_total,
                    cols=cfg.cols,
                    rows=cfg.rows,
                    rot=cfg.rotation_deg,
                    tip=tip_txt,
                )
            )

    # --- Export PDF ---
    def on_export_pdf_clicked(self) -> None:
        if self.pcb_doc is None:
            return

        cfg = self._current_config()
        placement = self.pcb_doc.compute_placement(cfg)

        if placement.any_overflow:
            ans = QMessageBox.warning(
                self,
                tr(self._lang, "dlg_overflow_title"),
                tr(self._lang, "dlg_overflow_msg"),
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No,
            )
            if ans != QMessageBox.StandardButton.Yes:
                return

        stem = self.pcb_doc.file_path.stem
        rot_suffix = f"_rot{cfg.rotation_deg}" if cfg.rotation_deg else ""
        default_name = f"{stem}_{cfg.cols}x{cfg.rows}{rot_suffix}_A4.pdf"
        default_path = str(Path(self._last_dir) / default_name)

        save_path, _ = QFileDialog.getSaveFileName(
            self,
            tr(self._lang, "dlg_save_title"),
            default_path,
            tr(self._lang, "dlg_save_filter"),
        )
        if not save_path:
            return

        if not save_path.lower().endswith(".pdf"):
            save_path += ".pdf"

        try:
            self.pcb_doc.export_tiled_pdf(save_path, cfg)
        except Exception as exc:
            QMessageBox.critical(
                self,
                tr(self._lang, "dlg_save_err_title"),
                tr(self._lang, "dlg_save_err_msg", err=str(exc)),
            )
            return

        self._last_dir = str(Path(save_path).parent)
        self.statusBar().showMessage(tr(self._lang, "status_saved", path=save_path), 7000)

        ans = QMessageBox.question(
            self,
            tr(self._lang, "dlg_done_title"),
            tr(self._lang, "dlg_done_msg", path=save_path),
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.Yes,
        )
        if ans == QMessageBox.StandardButton.Yes:
            if os.path.exists(save_path):
                QDesktopServices.openUrl(QUrl.fromLocalFile(save_path))


if __name__ == "__main__":
    configure_windows_app_id()
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    icon = load_app_icon()
    if not icon.isNull():
        app.setWindowIcon(icon)
    widget = MainWindow()
    widget.show()
    sys.exit(app.exec())
