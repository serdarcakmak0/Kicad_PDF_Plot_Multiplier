# This Python file uses the following encoding: utf-8
"""
Interactive A4 live preview widget for KiCad PCB PDF Multiplier.
Displays exact 1:1 scale proportions of the PCB grid on an A4 sheet,
highlights margin/page overflows, renders cut marks, and accepts drag-and-drop files.
"""

from __future__ import annotations

from pathlib import Path
from typing import Optional

from PySide6.QtCore import QPointF, QRectF, Qt, Signal
from PySide6.QtGui import (
    QColor,
    QDragEnterEvent,
    QDragLeaveEvent,
    QDropEvent,
    QFont,
    QFontMetricsF,
    QImage,
    QPainter,
    QPainterPath,
    QPen,
    QPixmap,
    QTransform,
)
from PySide6.QtWidgets import QWidget

from i18n import DEFAULT_LANG, SUPPORTED_LANGS, tr
from pcb_engine import GridConfig, PlacementResult, mm_to_pt, pt_to_mm

SUPPORTED_EXTENSIONS = {".pdf", ".png", ".jpg", ".jpeg", ".bmp"}


def extract_valid_file_from_mime(mime_data) -> Optional[str]:
    if not mime_data.hasUrls():
        return None
    for url in mime_data.urls():
        if url.isLocalFile():
            local_path = url.toLocalFile()
            if Path(local_path).suffix.lower() in SUPPORTED_EXTENSIONS:
                return local_path
    return None


class A4PreviewWidget(QWidget):
    fileDropped = Signal(str)

    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self.setAcceptDrops(True)
        self.setMinimumSize(380, 460)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setAutoFillBackground(False)

        self._lang: str = DEFAULT_LANG
        self._base_tile_pixmap: Optional[QPixmap] = None
        self._transformed_tile_pixmap: Optional[QPixmap] = None
        self._placement: Optional[PlacementResult] = None
        self._config: GridConfig = GridConfig()
        self._drag_active: bool = False

    def set_language(self, lang: str) -> None:
        self._lang = lang if lang in SUPPORTED_LANGS else DEFAULT_LANG
        self.update()

    def language(self) -> str:
        return self._lang

    @staticmethod
    def _effective_rotation_deg(cfg: GridConfig) -> int:
        if hasattr(cfg, "rotation_deg"):
            return int(cfg.rotation_deg) % 360
        return 90 if getattr(cfg, "rotate_90", False) else 0

    def clear_preview(self) -> None:
        self._base_tile_pixmap = None
        self._transformed_tile_pixmap = None
        self._placement = None
        self.update()

    def set_base_tile_image(self, width: int, height: int, rgb_bytes: bytes, stride: int) -> None:
        # Copy buffer into QImage so it owns its memory safely
        qimg = QImage(rgb_bytes, width, height, stride, QImage.Format.Format_RGB888).copy()
        self._base_tile_pixmap = QPixmap.fromImage(qimg)
        self._rebuild_transformed_pixmap()
        self.update()

    def update_state(self, placement: Optional[PlacementResult], config: GridConfig, rebuild_transform: bool = False) -> None:
        old_rot = self._effective_rotation_deg(self._config)
        new_rot = self._effective_rotation_deg(config)
        old_mir = self._config.mirror_horizontal
        self._placement = placement
        self._config = config
        if rebuild_transform or old_rot != new_rot or old_mir != config.mirror_horizontal:
            self._rebuild_transformed_pixmap()
        self.update()

    def _rebuild_transformed_pixmap(self) -> None:
        if self._base_tile_pixmap is None or self._base_tile_pixmap.isNull():
            self._transformed_tile_pixmap = None
            return

        pix = self._base_tile_pixmap
        rot_deg = self._effective_rotation_deg(self._config)
        if rot_deg != 0:
            # PyMuPDF show_pdf_page(rotate=deg) corresponds to QTransform().rotate(-float(deg)) in Qt screen space
            pix = pix.transformed(QTransform().rotate(-float(rot_deg)), Qt.TransformationMode.SmoothTransformation)
        if self._config.mirror_horizontal:
            pix = pix.transformed(QTransform().scale(-1.0, 1.0), Qt.TransformationMode.SmoothTransformation)
        self._transformed_tile_pixmap = pix

    # --- Drag & Drop Events ---
    def dragEnterEvent(self, event: QDragEnterEvent) -> None:
        if extract_valid_file_from_mime(event.mimeData()):
            self._drag_active = True
            event.acceptProposedAction()
            self.update()
        else:
            event.ignore()

    def dragLeaveEvent(self, event: QDragLeaveEvent) -> None:
        self._drag_active = False
        self.update()
        super().dragLeaveEvent(event)

    def dropEvent(self, event: QDropEvent) -> None:
        self._drag_active = False
        self.update()
        path = extract_valid_file_from_mime(event.mimeData())
        if path:
            event.acceptProposedAction()
            self.fileDropped.emit(path)
        else:
            event.ignore()

    @staticmethod
    def _draw_pill_badge(
        painter: QPainter,
        center_x: float,
        top_y: float,
        height: float,
        text: str,
        font: QFont,
        text_color: QColor,
        border_color: QColor,
        max_width: float,
    ) -> None:
        painter.setFont(font)
        fm = QFontMetricsF(font)
        text_w = fm.horizontalAdvance(text)
        pill_w = min(max_width, max(120.0, text_w + 28.0))
        pill_rect = QRectF(center_x - pill_w / 2.0, top_y, pill_w, height)

        path = QPainterPath()
        radius = height / 2.0
        path.addRoundedRect(pill_rect, radius, radius)
        painter.fillPath(path, QColor(10, 7, 22, 205))
        painter.setPen(QPen(border_color, 1.1))
        painter.drawPath(path)

        painter.setPen(text_color)
        painter.drawText(pill_rect, Qt.AlignmentFlag.AlignCenter, text)

    # --- Custom Painting ---
    def paintEvent(self, _event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform, True)

        w = float(self.width())
        h = float(self.height())

        # Keep canvas translucent so the animated lava-lamp backdrop shines vividly around the floating A4 paper

        page_w_mm, page_h_mm = self._config.page_size_mm
        page_w_pt = mm_to_pt(page_w_mm)
        page_h_pt = mm_to_pt(page_h_mm)

        # Leave comfortable padding around paper for top/bottom pill badges and ambient glow
        pad_top = 40.0
        pad_bottom = 42.0
        pad_sides = 36.0
        avail_w = max(80.0, w - 2.0 * pad_sides)
        avail_h = max(80.0, h - pad_top - pad_bottom)

        scale = min(avail_w / page_w_pt, avail_h / page_h_pt)
        paper_px_w = page_w_pt * scale
        paper_px_h = page_h_pt * scale
        paper_x = (w - paper_px_w) / 2.0
        paper_y = pad_top + (avail_h - paper_px_h) / 2.0
        paper_rect = QRectF(paper_x, paper_y, paper_px_w, paper_px_h)

        # Layered ambient neon cyan/magenta + deep dark drop shadow around the floating white A4 paper
        cyan_glow = QPainterPath()
        cyan_glow.addRoundedRect(paper_rect.adjusted(-7.0, -7.0, 5.0, 5.0), 6.0, 6.0)
        painter.fillPath(cyan_glow, QColor(6, 182, 212, 34))

        magenta_glow = QPainterPath()
        magenta_glow.addRoundedRect(paper_rect.adjusted(-3.0, -2.0, 10.0, 11.0), 6.0, 6.0)
        painter.fillPath(magenta_glow, QColor(236, 72, 153, 38))

        dark_shadow_outer = QPainterPath()
        dark_shadow_outer.addRoundedRect(paper_rect.adjusted(-2.0, 2.0, 9.0, 12.0), 4.0, 4.0)
        painter.fillPath(dark_shadow_outer, QColor(5, 3, 14, 155))

        dark_shadow_inner = QPainterPath()
        dark_shadow_inner.addRoundedRect(paper_rect.translated(3.0, 4.0), 2.0, 2.0)
        painter.fillPath(dark_shadow_inner, QColor(0, 0, 0, 130))

        # Crisp pure white A4 Paper (#ffffff) for 100% accurate PCB trace inspection
        painter.fillRect(paper_rect, QColor("#ffffff"))
        painter.setPen(QPen(QColor(103, 232, 249, 175), 1.2))
        painter.drawRect(paper_rect)

        # Usable margin dashed guide
        margin_pt = mm_to_pt(self._config.margin_mm)
        if margin_pt > 0 and (2 * margin_pt < page_w_pt) and (2 * margin_pt < page_h_pt):
            m_rect = QRectF(
                paper_x + margin_pt * scale,
                paper_y + margin_pt * scale,
                (page_w_pt - 2.0 * margin_pt) * scale,
                (page_h_pt - 2.0 * margin_pt) * scale,
            )
            margin_pen = QPen(QColor(124, 58, 237, 115), 1.0, Qt.PenStyle.DashLine)
            painter.setPen(margin_pen)
            painter.drawRect(m_rect)

        # Empty placeholder vs Loaded PCB Grid
        if self._placement is None or self._transformed_tile_pixmap is None:
            self._draw_empty_placeholder(painter, paper_rect)
        else:
            self._draw_pcb_grid(painter, paper_rect, scale)

        # Top dark translucent pill badge drawn above grid so overflowing tiles never obscure it
        ruler_font = QFont(self.font())
        ruler_font.setPointSize(9)
        ruler_font.setBold(True)
        orient_key = "preview_orient_landscape" if self._config.landscape_page else "preview_orient_portrait"
        orient_label = tr(self._lang, orient_key)
        rot_deg = self._effective_rotation_deg(self._config)
        top_title = tr(
            self._lang,
            "preview_header",
            orient=orient_label,
            pw=page_w_mm,
            ph=page_h_mm,
            rot=rot_deg,
        )
        self._draw_pill_badge(
            painter=painter,
            center_x=w / 2.0,
            top_y=max(4.0, paper_y - 31.0),
            height=23.0,
            text=top_title,
            font=ruler_font,
            text_color=QColor("#67e8f9"),
            border_color=QColor(103, 232, 249, 125),
            max_width=w - 20.0,
        )

        # Drag-over highlight overlay
        if self._drag_active:
            overlay = QRectF(6, 6, w - 12, h - 12)
            overlay_path = QPainterPath()
            overlay_path.addRoundedRect(overlay, 10.0, 10.0)
            painter.fillPath(overlay_path, QColor(14, 10, 30, 170))
            pen = QPen(QColor("#67e8f9"), 2.5, Qt.PenStyle.DashLine)
            painter.setPen(pen)
            painter.drawRoundedRect(overlay, 10.0, 10.0)

            drop_font = QFont(self.font())
            drop_font.setPointSize(13)
            drop_font.setBold(True)
            painter.setFont(drop_font)
            painter.setPen(QColor("#67e8f9"))
            painter.drawText(overlay, Qt.AlignmentFlag.AlignCenter, tr(self._lang, "preview_drag_drop"))

        painter.end()

    def _draw_empty_placeholder(self, painter: QPainter, paper_rect: QRectF) -> None:
        inner = paper_rect.adjusted(24, 24, -24, -24)
        pen = QPen(QColor("#cbd5e1"), 1.5, Qt.PenStyle.DashLine)
        painter.setPen(pen)
        painter.drawRoundedRect(inner, 8.0, 8.0)

        title_font = QFont(self.font())
        title_font.setPointSize(11)
        title_font.setBold(True)
        painter.setFont(title_font)
        painter.setPen(QColor("#475569"))
        painter.drawText(
            inner,
            Qt.AlignmentFlag.AlignCenter,
            tr(self._lang, "preview_empty"),
        )

    def _draw_pcb_grid(self, painter: QPainter, paper_rect: QRectF, scale: float) -> None:
        assert self._placement is not None
        assert self._transformed_tile_pixmap is not None

        paper_x = paper_rect.x()
        paper_y = paper_rect.y()

        # Draw cut marks first so PCB artwork sits cleanly above
        if self._config.draw_cut_marks and self._placement.cell_rects_pt:
            self._draw_preview_cut_marks(painter, paper_rect, scale)

        src_rect = QRectF(self._transformed_tile_pixmap.rect())

        for cell_pt, fits in self._placement.cell_rects_pt:
            dst = QRectF(
                paper_x + cell_pt.x0 * scale,
                paper_y + cell_pt.y0 * scale,
                cell_pt.width * scale,
                cell_pt.height * scale,
            )
            painter.drawPixmap(dst, self._transformed_tile_pixmap, src_rect)

            if fits:
                # Subtle cyan/emerald border showing detected/cropped tile bounds on paper
                painter.setPen(QPen(QColor(6, 182, 212, 160), 1.0))
                painter.drawRect(dst)
            else:
                # Vivid coral/magenta overflow highlight if tile exceeds usable A4 margin/page
                painter.fillRect(dst, QColor(244, 63, 94, 80))
                painter.setPen(QPen(QColor("#e11d48"), 1.6))
                painter.drawRect(dst)

        # Bottom dark translucent pill badge below the A4 sheet
        info_font = QFont(self.font())
        info_font.setPointSize(9)
        info_font.setBold(True)
        tw_mm = pt_to_mm(self._placement.tile_width_pt)
        th_mm = pt_to_mm(self._placement.tile_height_pt)
        total = self._placement.total_copies
        if self._placement.any_overflow:
            text_col = QColor("#fb7185")
            border_col = QColor(251, 113, 133, 150)
            status_txt = tr(
                self._lang,
                "preview_footer_overflow",
                tw=tw_mm,
                th=th_mm,
                max_c=self._placement.max_fit_cols,
                max_r=self._placement.max_fit_rows,
            )
        else:
            text_col = QColor("#e2e8f0")
            border_col = QColor(139, 92, 246, 135)
            status_txt = tr(
                self._lang,
                "preview_footer_ok",
                tw=tw_mm,
                th=th_mm,
                cols=self._config.cols,
                rows=self._config.rows,
                total=total,
            )

        self._draw_pill_badge(
            painter=painter,
            center_x=float(self.width()) / 2.0,
            top_y=min(float(self.height()) - 28.0, paper_rect.bottom() + 9.0),
            height=24.0,
            text=status_txt,
            font=info_font,
            text_color=text_col,
            border_color=border_col,
            max_width=float(self.width()) - 18.0,
        )

    def _draw_preview_cut_marks(self, painter: QPainter, paper_rect: QRectF, scale: float) -> None:
        assert self._placement is not None
        cols = max(1, self._config.cols)
        rows = max(1, self._config.rows)
        gap_x_pt = mm_to_pt(self._config.gap_x_mm)
        gap_y_pt = mm_to_pt(self._config.gap_y_mm)
        ext_pt = mm_to_pt(4.0)

        first_rect = self._placement.cell_rects_pt[0][0]
        last_rect = self._placement.cell_rects_pt[-1][0]

        grid_x0 = first_rect.x0 - gap_x_pt / 2.0
        grid_y0 = first_rect.y0 - gap_y_pt / 2.0
        grid_x1 = last_rect.x1 + gap_x_pt / 2.0
        grid_y1 = last_rect.y1 + gap_y_pt / 2.0

        line_y0 = max(0.0, grid_y0 - ext_pt)
        line_y1 = min(self._placement.page_height_pt, grid_y1 + ext_pt)
        line_x0 = max(0.0, grid_x0 - ext_pt)
        line_x1 = min(self._placement.page_width_pt, grid_x1 + ext_pt)

        px0 = paper_rect.x()
        py0 = paper_rect.y()

        cut_pen = QPen(QColor(120, 130, 145, 190), 1.0, Qt.PenStyle.DashLine)
        painter.setPen(cut_pen)

        xs = [first_rect.x0 - gap_x_pt / 2.0]
        for c in range(cols - 1):
            r_cur = self._placement.cell_rects_pt[c][0]
            xs.append(r_cur.x1 + gap_x_pt / 2.0)
        xs.append(last_rect.x1 + gap_x_pt / 2.0)

        for x in xs:
            if 0.0 <= x <= self._placement.page_width_pt:
                sx = px0 + x * scale
                painter.drawLine(QPointF(sx, py0 + line_y0 * scale), QPointF(sx, py0 + line_y1 * scale))

        ys = [first_rect.y0 - gap_y_pt / 2.0]
        for r in range(rows - 1):
            r_cur = self._placement.cell_rects_pt[r * cols][0]
            ys.append(r_cur.y1 + gap_y_pt / 2.0)
        ys.append(last_rect.y1 + gap_y_pt / 2.0)

        for y in ys:
            if 0.0 <= y <= self._placement.page_height_pt:
                sy = py0 + y * scale
                painter.drawLine(QPointF(px0 + line_x0 * scale, sy), QPointF(px0 + line_x1 * scale, sy))
