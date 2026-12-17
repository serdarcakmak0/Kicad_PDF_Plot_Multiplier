# This Python file uses the following encoding: utf-8
"""
PCB PDF Multiplier - Vector Auto-Crop & 1:1 A4 Tiling Engine.
Preserves 100% physical 1:1 vector scale for PCB toner transfer printing.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from pathlib import Path
from typing import List, Tuple

import numpy as np
import pymupdf

PT_PER_MM = 72.0 / 25.4
MM_PER_PT = 25.4 / 72.0

A4_PORTRAIT_MM = (210.0, 297.0)
A4_LANDSCAPE_MM = (297.0, 210.0)


def mm_to_pt(mm: float) -> float:
    return mm * PT_PER_MM


def pt_to_mm(pt: float) -> float:
    return pt * MM_PER_PT


@dataclass
class GridConfig:
    landscape_page: bool = False
    cols: int = 2
    rows: int = 3
    margin_mm: float = 10.0
    gap_x_mm: float = 5.0
    gap_y_mm: float = 5.0
    center_on_page: bool = True
    auto_crop: bool = True
    crop_padding_mm: float = 0.5
    rotation_deg: int = 0
    rotate_90: bool = False
    mirror_horizontal: bool = False
    draw_cut_marks: bool = False

    def __post_init__(self) -> None:
        if self.rotation_deg == 0 and self.rotate_90:
            self.rotation_deg = 90
        self.rotation_deg = (int(round(self.rotation_deg / 90.0)) * 90) % 360
        self.rotate_90 = (self.rotation_deg % 180) == 90

    @property
    def page_size_mm(self) -> Tuple[float, float]:
        return A4_LANDSCAPE_MM if self.landscape_page else A4_PORTRAIT_MM

    @property
    def page_size_pt(self) -> Tuple[float, float]:
        w_mm, h_mm = self.page_size_mm
        return mm_to_pt(w_mm), mm_to_pt(h_mm)


@dataclass
class PlacementResult:
    clip_rect_pt: pymupdf.Rect
    tile_width_pt: float
    tile_height_pt: float
    page_width_pt: float
    page_height_pt: float
    margin_pt: float
    cell_rects_pt: List[Tuple[pymupdf.Rect, bool]]  # (target_rect, fits_inside_usable_area)
    max_fit_cols: int
    max_fit_rows: int
    alt_rot_fit_cols: int
    alt_rot_fit_rows: int

    @property
    def tile_width_mm(self) -> float:
        return pt_to_mm(self.tile_width_pt)

    @property
    def tile_height_mm(self) -> float:
        return pt_to_mm(self.tile_height_pt)

    @property
    def any_overflow(self) -> bool:
        return any(not fits for _, fits in self.cell_rects_pt)

    @property
    def total_copies(self) -> int:
        return len(self.cell_rects_pt)


class PcbDocument:
    """Loads a PCB PDF (or image), normalizes page rotation, and detects the exact circuit bbox."""

    def __init__(self, file_path: str | Path):
        self.file_path = Path(file_path)
        raw_doc = pymupdf.open(str(self.file_path))
        if len(raw_doc) == 0:
            raw_doc.close()
            raise ValueError("Dosya boş veya geçerli bir sayfa içermiyor.")

        # Convert non-PDF inputs (PNG/JPG/etc.) into a single-page PDF document
        if not raw_doc.is_pdf:
            pdf_bytes = raw_doc.convert_to_pdf()
            raw_doc.close()
            raw_doc = pymupdf.open("pdf", pdf_bytes)

        # Normalize page 0 if it carries a PDF /Rotate metadata flag so clip rects stay exact
        page0 = raw_doc[0]
        if page0.rotation != 0:
            norm_doc = pymupdf.open()
            vis_rect = page0.rect
            norm_page = norm_doc.new_page(width=vis_rect.width, height=vis_rect.height)
            norm_page.show_pdf_page(norm_page.rect, raw_doc, 0)
            raw_doc.close()
            self.doc = norm_doc
        else:
            self.doc = raw_doc

        self.page = self.doc[0]
        self.page_rect: pymupdf.Rect = self.page.rect
        self.detected_circuit_rect: pymupdf.Rect = self._detect_circuit_bbox()

    def close(self) -> None:
        if self.doc is not None:
            self.doc.close()
            self.doc = None

    def _detect_circuit_bbox(self) -> pymupdf.Rect:
        """
        Hybrid pixel + vector circuit detector:
        1. Renders page in grayscale to locate visible ink/copper (ignores invisible/white background boxes).
        2. Refines the bounding box with exact CAD vector coordinates from get_bboxlog() inside that region.
        """
        dpi = 250
        pix = self.page.get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY, alpha=False)
        arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width)

        # Threshold: anything darker than near-white (248/255) counts as circuit ink/outline
        mask = arr < 248
        ys, xs = np.where(mask)

        if len(xs) == 0:
            # Blank page fallback
            return pymupdf.Rect(self.page_rect)

        scale = 72.0 / dpi
        px_rect = pymupdf.Rect(
            float(xs.min()) * scale,
            float(ys.min()) * scale,
            float(xs.max() + 1) * scale,
            float(ys.max() + 1) * scale,
        ) & self.page_rect

        # Vector refinement: collect vector paths that fall within pixel bbox (+3 pt tolerance)
        search_region = (px_rect + (-3.0, -3.0, 3.0, 3.0)) & self.page_rect
        vec_rects: List[pymupdf.Rect] = []
        try:
            for _kind, bbox_tuple in self.page.get_bboxlog():
                r = pymupdf.Rect(bbox_tuple)
                if r.is_empty or r.is_infinite:
                    continue
                # Ignore full-page background frames if pixel bbox is smaller
                if (
                    r.width >= self.page_rect.width * 0.96
                    and r.height >= self.page_rect.height * 0.96
                    and (px_rect.width < self.page_rect.width * 0.92 or px_rect.height < self.page_rect.height * 0.92)
                ):
                    continue
                if (
                    r.x0 >= search_region.x0
                    and r.y0 >= search_region.y0
                    and r.x1 <= search_region.x1
                    and r.y1 <= search_region.y1
                ):
                    vec_rects.append(r)
        except Exception:
            vec_rects = []

        if vec_rects:
            union_rect = pymupdf.Rect(vec_rects[0])
            for r in vec_rects[1:]:
                union_rect |= r
            # Sanity check: ensure vector union covers most of the visible ink bbox
            if union_rect.width >= px_rect.width * 0.90 and union_rect.height >= px_rect.height * 0.90:
                return union_rect & self.page_rect

        return px_rect

    def get_clip_rect(self, auto_crop: bool, padding_mm: float) -> pymupdf.Rect:
        if not auto_crop:
            return pymupdf.Rect(self.page_rect)
        pad_pt = mm_to_pt(max(0.0, padding_mm))
        expanded = self.detected_circuit_rect + (-pad_pt, -pad_pt, pad_pt, pad_pt)
        clipped = expanded & self.page_rect
        if clipped.is_empty:
            return pymupdf.Rect(self.page_rect)
        return clipped

    def render_tile_pixmap(self, clip_rect: pymupdf.Rect, dpi: int = 220) -> pymupdf.Pixmap:
        return self.page.get_pixmap(dpi=dpi, clip=clip_rect, alpha=False)

    @staticmethod
    def _calc_max_fit(usable_w: float, usable_h: float, tile_w: float, tile_h: float, gap_x: float, gap_y: float) -> Tuple[int, int]:
        if tile_w <= 0 or tile_h <= 0:
            return 1, 1
        max_c = int(math.floor((usable_w + gap_x + 1e-4) / (tile_w + gap_x))) if usable_w >= tile_w else 0
        max_r = int(math.floor((usable_h + gap_y + 1e-4) / (tile_h + gap_y))) if usable_h >= tile_h else 0
        return max(0, max_c), max(0, max_r)

    def compute_placement(self, cfg: GridConfig) -> PlacementResult:
        clip_rect = self.get_clip_rect(cfg.auto_crop, cfg.crop_padding_mm)
        swap_axes = (cfg.rotation_deg % 180) == 90
        tile_w = clip_rect.height if swap_axes else clip_rect.width
        tile_h = clip_rect.width if swap_axes else clip_rect.height

        page_w, page_h = cfg.page_size_pt
        margin_pt = mm_to_pt(cfg.margin_mm)
        gap_x_pt = mm_to_pt(cfg.gap_x_mm)
        gap_y_pt = mm_to_pt(cfg.gap_y_mm)

        usable_w = max(0.0, page_w - 2.0 * margin_pt)
        usable_h = max(0.0, page_h - 2.0 * margin_pt)

        max_cols, max_rows = self._calc_max_fit(usable_w, usable_h, tile_w, tile_h, gap_x_pt, gap_y_pt)
        alt_cols, alt_rows = self._calc_max_fit(usable_w, usable_h, tile_h, tile_w, gap_x_pt, gap_y_pt)

        cols = max(1, cfg.cols)
        rows = max(1, cfg.rows)

        total_grid_w = cols * tile_w + (cols - 1) * gap_x_pt
        total_grid_h = rows * tile_h + (rows - 1) * gap_y_pt

        if cfg.center_on_page:
            start_x = (page_w - total_grid_w) / 2.0
            start_y = (page_h - total_grid_h) / 2.0
        else:
            start_x = margin_pt
            start_y = margin_pt

        usable_rect = pymupdf.Rect(
            margin_pt - 0.15,
            margin_pt - 0.15,
            page_w - margin_pt + 0.15,
            page_h - margin_pt + 0.15,
        )

        cells: List[Tuple[pymupdf.Rect, bool]] = []
        for r in range(rows):
            y0 = start_y + r * (tile_h + gap_y_pt)
            for c in range(cols):
                x0 = start_x + c * (tile_w + gap_x_pt)
                rect = pymupdf.Rect(x0, y0, x0 + tile_w, y0 + tile_h)
                fits = (
                    rect.x0 >= usable_rect.x0
                    and rect.y0 >= usable_rect.y0
                    and rect.x1 <= usable_rect.x1
                    and rect.y1 <= usable_rect.y1
                )
                cells.append((rect, fits))

        return PlacementResult(
            clip_rect_pt=clip_rect,
            tile_width_pt=tile_w,
            tile_height_pt=tile_h,
            page_width_pt=page_w,
            page_height_pt=page_h,
            margin_pt=margin_pt,
            cell_rects_pt=cells,
            max_fit_cols=max_cols,
            max_fit_rows=max_rows,
            alt_rot_fit_cols=alt_cols,
            alt_rot_fit_rows=alt_rows,
        )

    def export_tiled_pdf(self, output_path: str | Path, cfg: GridConfig) -> PlacementResult:
        """
        Exports a 100% vector, 1:1 physical scale A4 PDF with the configured grid,
        rotation, horizontal mirroring, and optional cut guide lines.
        """
        placement = self.compute_placement(cfg)
        doc_out = pymupdf.open()
        page_out = doc_out.new_page(width=placement.page_width_pt, height=placement.page_height_pt)

        rot_angle = int(cfg.rotation_deg) % 360
        page_bounds = page_out.rect

        for cell_rect, _fits in placement.cell_rects_pt:
            # Skip tiles completely outside the physical A4 page
            if not cell_rect.intersects(page_bounds):
                continue

            page_out.show_pdf_page(
                cell_rect,
                self.doc,
                0,
                clip=placement.clip_rect_pt,
                rotate=rot_angle,
                keep_proportion=False,  # cell_rect is already exact 1:1 with rotated clip_rect
            )

            if cfg.mirror_horizontal:
                streams = page_out.get_contents()
                if streams:
                    last_xref = streams[-1]
                    raw_stream = doc_out.xref_stream(last_xref).decode("latin1")
                    tx = cell_rect.x0 + cell_rect.x1
                    mirrored = f"q -1 0 0 1 {tx:.6f} 0 cm\n{raw_stream}\nQ\n"
                    doc_out.update_stream(last_xref, mirrored.encode("latin1"))

        if cfg.draw_cut_marks and placement.cell_rects_pt:
            self._draw_vector_cut_marks(page_out, placement, cfg)

        doc_out.save(str(output_path), garbage=4, deflate=True)
        doc_out.close()
        return placement

    @staticmethod
    def _draw_vector_cut_marks(page_out: pymupdf.Page, placement: PlacementResult, cfg: GridConfig) -> None:
        cols = max(1, cfg.cols)
        rows = max(1, cfg.rows)
        gap_x_pt = mm_to_pt(cfg.gap_x_mm)
        gap_y_pt = mm_to_pt(cfg.gap_y_mm)
        ext_pt = mm_to_pt(4.0)

        first_rect = placement.cell_rects_pt[0][0]
        last_rect = placement.cell_rects_pt[-1][0]

        grid_x0 = first_rect.x0 - gap_x_pt / 2.0
        grid_y0 = first_rect.y0 - gap_y_pt / 2.0
        grid_x1 = last_rect.x1 + gap_x_pt / 2.0
        grid_y1 = last_rect.y1 + gap_y_pt / 2.0

        line_y0 = max(0.0, grid_y0 - ext_pt)
        line_y1 = min(placement.page_height_pt, grid_y1 + ext_pt)
        line_x0 = max(0.0, grid_x0 - ext_pt)
        line_x1 = min(placement.page_width_pt, grid_x1 + ext_pt)

        shape = page_out.new_shape()

        # Vertical cut lines (outer edges + midpoints between columns)
        xs = [first_rect.x0 - gap_x_pt / 2.0]
        for c in range(cols - 1):
            r_cur = placement.cell_rects_pt[c][0]
            xs.append(r_cur.x1 + gap_x_pt / 2.0)
        xs.append(last_rect.x1 + gap_x_pt / 2.0)

        for x in xs:
            if 0.0 <= x <= placement.page_width_pt:
                shape.draw_line(pymupdf.Point(x, line_y0), pymupdf.Point(x, line_y1))

        # Horizontal cut lines (outer edges + midpoints between rows)
        ys = [first_rect.y0 - gap_y_pt / 2.0]
        for r in range(rows - 1):
            r_cur = placement.cell_rects_pt[r * cols][0]
            ys.append(r_cur.y1 + gap_y_pt / 2.0)
        ys.append(last_rect.y1 + gap_y_pt / 2.0)

        for y in ys:
            if 0.0 <= y <= placement.page_height_pt:
                shape.draw_line(pymupdf.Point(line_x0, y), pymupdf.Point(line_x1, y))

        shape.finish(
            color=(0.55, 0.55, 0.55),
            width=0.35,
            dashes="[3 3] 0",
        )
        shape.commit()
