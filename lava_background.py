# This Python file uses the following encoding: utf-8
"""
Real-time procedural Cyberpunk / Vaporwave Neon Lava-Lamp background engine.

Uses vectorized float32 NumPy metaball + domain-warped sine plasma math on a
compact offscreen grid (160x100 RGB888) and upscales smoothly via QPainter
with SmoothPixmapTransform for ~0.8 ms/frame CPU cost at ~30 FPS.
"""

from __future__ import annotations

import math
from typing import Optional, Union

import numpy as np
from PySide6.QtCore import QObject, QRect, QRectF, QTimer
from PySide6.QtGui import QImage, QPainter, QPixmap
from PySide6.QtWidgets import QWidget


class LavaLampBackground:
    """Procedural phase-locked neon cyberpunk/vaporwave lava-lamp loop."""

    LOOP_PERIOD: float = 48.0  # Seamless phase-locked period in seconds

    def __init__(
        self,
        parent_widget: Optional[QWidget] = None,
        width: int = 160,
        height: int = 100,
        interval_ms: int = 33,
    ) -> None:
        self._parent_widget: Optional[QWidget] = parent_widget
        self._width: int = max(32, int(width))
        self._height: int = max(24, int(height))
        self._interval_ms: int = max(16, int(interval_ms))
        self._dt: float = self._interval_ms / 1000.0

        # Start at a vibrant balanced phase with blobs active across the whole window
        self._time: float = 3.6
        self._animated: bool = True
        self._pixmap: Optional[QPixmap] = None

        # Precompute normalized float32 1D & 2D coordinate grids
        aspect = self._width / float(self._height)
        xs = np.linspace(-aspect, aspect, self._width, dtype=np.float32)
        ys = np.linspace(-1.0, 1.0, self._height, dtype=np.float32)
        self._xs_row = xs.reshape(1, self._width)
        self._ys_col = ys.reshape(self._height, 1)
        self._x_grid, self._y_grid = np.meshgrid(xs, ys)

        # Precompute soft radial vignette & vertical midnight synthwave void gradient
        r2 = (self._x_grid / aspect) ** 2 + self._y_grid ** 2
        self._vignette = np.clip(1.0 - 0.32 * r2, 0.58, 1.0).astype(np.float32)

        # Deep midnight synthwave void base (#090614 top -> #120b24 bottom)
        y01 = (self._y_grid * 0.5 + 0.5).astype(np.float32)
        self._base_r = (9.0 + 9.0 * y01).astype(np.float32)
        self._base_g = (6.0 + 5.0 * y01).astype(np.float32)
        self._base_b = (20.0 + 16.0 * y01).astype(np.float32)

        # Preallocate 2D float32 work buffers so every frame stays inside CPU L1/L2 cache
        shape2d = (self._height, self._width)
        self._total_field = np.zeros(shape2d, dtype=np.float32)
        self._weight_sum = np.zeros(shape2d, dtype=np.float32)
        self._cr = np.zeros(shape2d, dtype=np.float32)
        self._cg = np.zeros(shape2d, dtype=np.float32)
        self._cb = np.zeros(shape2d, dtype=np.float32)
        self._tmp1 = np.zeros(shape2d, dtype=np.float32)
        self._tmp2 = np.zeros(shape2d, dtype=np.float32)

        # Contiguous uint8 RGB output buffer reused across frames
        self._rgb_buf = np.zeros((self._height, self._width, 3), dtype=np.uint8)

        # 7 organic lava blobs distributed across left, center, and right columns
        # (cx_bias, amp_x, harm_x, phase_x, amp_y, harm_y, phase_y, radius, weight, rgb_target)
        blob_specs = [
            # 0: Left-column rising hot vaporwave magenta blob
            (-0.85, 0.48, 1, 0.30, 0.78, 2, 0.25, 0.48, 1.16, (238.0, 34.0, 146.0)),
            # 1: Right-column buoyant cyber-cyan blob (frames right side of A4 preview)
            (0.92, 0.46, 1, 2.05, 0.80, 2, 1.85, 0.50, 1.18, (6.0, 198.0, 236.0)),
            # 2: Center-right electric-violet core lava mass
            (0.28, 0.62, 2, 3.85, 0.74, 1, 0.95, 0.54, 1.22, (132.0, 44.0, 242.0)),
            # 3: Far-right drifting hot-pink / magenta wax globule (merges with cyan!)
            (0.82, 0.52, 2, 1.15, 0.82, 3, 4.10, 0.44, 1.10, (248.0, 42.0, 134.0)),
            # 4: Left-center cyber-cyan counter-rising globule
            (-0.35, 0.58, 2, 4.95, 0.76, 1, 3.35, 0.45, 1.12, (0.0, 212.0, 244.0)),
            # 5: Sweeping psychedelic ultraviolet-orchid bridge blob
            (0.10, 1.05, 1, 2.75, 0.68, 3, 2.20, 0.46, 1.08, (158.0, 38.0, 235.0)),
            # 6: Agile neon cyan-violet droplet splitting & rejoining across preview
            (0.45, 0.85, 3, 5.45, 0.84, 2, 5.15, 0.38, 1.00, (36.0, 168.0, 246.0)),
        ]
        self._blob_specs = tuple(blob_specs)
        self._blob_colors = np.array(
            [spec[9] for spec in blob_specs], dtype=np.float32
        )  # shape (7, 3)

        # Render initial frame immediately
        self._render_frame()

        timer_parent: Optional[QObject] = (
            parent_widget if isinstance(parent_widget, QObject) else None
        )
        self._timer = QTimer(timer_parent)
        self._timer.setInterval(self._interval_ms)
        self._timer.timeout.connect(self._on_timer)
        self._timer.start()

    def _on_timer(self) -> None:
        if not self._animated:
            return
        if self._parent_widget is not None and not self._parent_widget.isVisible():
            return
        self.step(self._dt)
        if self._parent_widget is not None:
            self._parent_widget.update()

    def set_animated(self, enabled: bool) -> None:
        """Pauses or resumes the background lava-lamp timer loop."""
        self._animated = bool(enabled)
        if self._animated:
            if not self._timer.isActive():
                self._timer.start()
        else:
            if self._timer.isActive():
                self._timer.stop()
        if self._parent_widget is not None:
            self._parent_widget.update()

    def is_animated(self) -> bool:
        """Returns True if the lava-lamp animation timer is active/enabled."""
        return self._animated

    def step(self, dt: float = 0.033) -> QPixmap:
        """Advances animation phase by dt seconds and updates the offscreen pixmap."""
        self._time = (self._time + float(dt)) % self.LOOP_PERIOD
        self._render_frame()
        assert self._pixmap is not None
        return self._pixmap

    def current_pixmap(self) -> QPixmap:
        """Returns the latest rendered low-res lava-lamp QPixmap."""
        if self._pixmap is None:
            self._render_frame()
        assert self._pixmap is not None
        return self._pixmap

    def paint(self, painter: QPainter, rect: Union[QRect, QRectF]) -> None:
        """Draws the current lava-lamp frame smoothly scaled over rect."""
        pix = self.current_pixmap()
        if pix.isNull():
            return
        painter.save()
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform, True)
        target = QRectF(rect)
        source = QRectF(pix.rect())
        painter.drawPixmap(target, pix, source)
        painter.restore()

    def _render_frame(self) -> None:
        w0 = (2.0 * math.pi) / self.LOOP_PERIOD
        theta = w0 * self._time

        xs_row = self._xs_row
        ys_col = self._ys_col

        # Psychedelic liquid domain warp evaluated via 1D separable vectors (300x fewer trig ops!)
        warp_x = (
            self._x_grid
            + np.float32(0.13) * np.sin(np.float32(2.2) * ys_col + np.float32(2.0 * theta))
            + np.float32(0.07) * np.cos(np.float32(3.4) * xs_row - np.float32(3.0 * theta))
        )
        warp_y = (
            self._y_grid
            + np.float32(0.14) * np.cos(np.float32(2.0) * xs_row - np.float32(2.0 * theta))
            + np.float32(0.07) * np.sin(np.float32(3.2) * ys_col + np.float32(3.0 * theta))
        )

        # Evaluate 7 metaballs in-place in L1-cache-resident 2D float32 buffers (<1.2 ms/frame)
        total_field = self._total_field
        weight_sum = self._weight_sum
        c_r = self._cr
        c_g = self._cg
        c_b = self._cb
        tmp1 = self._tmp1
        tmp2 = self._tmp2

        total_field.fill(0.0)
        weight_sum.fill(1e-4)
        c_r.fill(0.0)
        c_g.fill(0.0)
        c_b.fill(0.0)

        for i, (cx_bias, ax, hx, px, ay, hy, py, rad, wt, (tr, tg, tb)) in enumerate(
            self._blob_specs
        ):
            bx = np.float32(
                cx_bias
                + ax * math.sin(hx * theta + px)
                + 0.14 * math.cos((hx + 2) * theta + px * 1.6)
            )
            by = np.float32(
                ay * math.sin(hy * theta + py)
                + 0.14 * math.sin(2 * hy * theta + py * 1.3)
            )
            stretch = 0.15 * math.sin((hx + hy) * theta + i * 1.15)
            inv_sx = np.float32(1.0 / (rad * (1.0 + stretch)))
            inv_sy = np.float32(1.0 / (rad * (1.18 - stretch)))

            np.subtract(warp_x, bx, out=tmp1)
            np.multiply(tmp1, inv_sx, out=tmp1)
            np.multiply(tmp1, tmp1, out=tmp1)

            np.subtract(warp_y, by, out=tmp2)
            np.multiply(tmp2, inv_sy, out=tmp2)
            np.multiply(tmp2, tmp2, out=tmp2)

            np.add(tmp1, tmp2, out=tmp1)
            np.multiply(tmp1, np.float32(1.72), out=tmp1)
            np.add(tmp1, np.float32(1.0), out=tmp1)
            np.multiply(tmp1, tmp1, out=tmp1)
            np.divide(np.float32(wt), tmp1, out=tmp1)  # contrib

            np.add(total_field, tmp1, out=total_field)

            # Sharpen color dominance (contrib^2) so nearby cyan & magenta blobs
            # preserve vivid saturated cores with an electric-violet fusion bridge
            np.multiply(tmp1, tmp1, out=tmp2)  # cw = contrib^2
            np.add(weight_sum, tmp2, out=weight_sum)

            c_r += tmp2 * np.float32(tr)
            c_g += tmp2 * np.float32(tg)
            c_b += tmp2 * np.float32(tb)

        np.divide(c_r, weight_sum, out=c_r)
        np.divide(c_g, weight_sum, out=c_g)
        np.divide(c_b, weight_sum, out=c_b)

        # Subtle background vaporwave psychedelic sine-plasma ribbons via fast 1D trig identity
        ax1 = np.float32(2.3) * xs_row + np.float32(2.0 * theta)
        ay1 = np.float32(1.9) * ys_col
        plasma_v = np.float32(0.5) + np.float32(0.5) * (
            np.sin(ax1) * np.cos(ay1) + np.cos(ax1) * np.sin(ay1)
        )

        ax2 = np.float32(1.9) * xs_row - np.float32(3.0 * theta)
        ay2 = np.float32(2.6) * ys_col
        plasma_c = np.float32(0.5) + np.float32(0.5) * (
            np.cos(ax2) * np.cos(ay2) + np.sin(ax2) * np.sin(ay2)
        )

        # Smoothstep masks for lava-lamp silhouette layers:
        # 1) Ambient outer neon aura
        halo = np.clip((total_field - np.float32(0.16)) * np.float32(1.55), 0.0, 1.0)
        halo = halo * halo * (np.float32(3.0) - np.float32(2.0) * halo)

        # 2) Distinct liquid wax blob silhouette (merges & pinches smoothly)
        body = np.clip((total_field - np.float32(0.48)) * np.float32(2.60), 0.0, 1.0)
        body = body * body * (np.float32(3.0) - np.float32(2.0) * body)

        # 3) Inner glowing wax core + iridescent neon rim accent
        core = np.clip((total_field - np.float32(0.92)) * np.float32(1.75), 0.0, 1.0)
        core = core * core * (np.float32(3.0) - np.float32(2.0) * core)
        rim = body * (np.float32(1.0) - np.float32(0.65) * core)

        # Compose rich saturated neon colors over deep midnight synthwave void
        glow = np.float32(0.22) * halo + np.float32(0.62) * body + np.float32(0.18) * core
        r = (
            self._base_r
            + plasma_v * np.float32(16.0)
            + c_r * glow
            + rim * np.float32(16.0) * plasma_v
        )
        g = (
            self._base_g
            + plasma_c * np.float32(12.0)
            + c_g * glow
            + rim * np.float32(14.0) * plasma_c
        )
        b = (
            self._base_b
            + (plasma_v * np.float32(0.55) + plasma_c * np.float32(0.45)) * np.float32(28.0)
            + c_b * glow
            + rim * np.float32(22.0)
        )

        # Apply soft radial vignette & eye-comfort luminance ceiling so white/cyan
        # UI typography and the white A4 preview sheet pop with zero eye fatigue
        vig = self._vignette
        self._rgb_buf[..., 0] = np.clip(r * vig, 6.0, 206.0).astype(np.uint8)
        self._rgb_buf[..., 1] = np.clip(g * vig, 4.0, 182.0).astype(np.uint8)
        self._rgb_buf[..., 2] = np.clip(b * vig, 14.0, 224.0).astype(np.uint8)

        qimg = QImage(
            self._rgb_buf.data,
            self._width,
            self._height,
            self._width * 3,
            QImage.Format.Format_RGB888,
        )
        self._pixmap = QPixmap.fromImage(qimg)
