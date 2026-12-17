# This Python file uses the following encoding: utf-8
"""
Internationalization (i18n) dictionary and translation helper for
KiCad PCB PDF Multiplier (English & Turkish).
"""

from __future__ import annotations

from typing import Any

DEFAULT_LANG = "en"
SUPPORTED_LANGS = ("en", "tr")

# Default decimal precision when float arguments are passed unformatted to tr()
_FLOAT_PRECISION: dict[tuple[str, str], int] = {
    ("drop_loaded", "w"): 0,
    ("drop_loaded", "h"): 0,
    ("circuit_size_cropped", "raw_w"): 2,
    ("circuit_size_cropped", "raw_h"): 2,
    ("circuit_size_cropped", "tw"): 1,
    ("circuit_size_cropped", "th"): 1,
    ("circuit_size_full", "tw"): 1,
    ("circuit_size_full", "th"): 1,
    ("preview_header", "pw"): 0,
    ("preview_header", "ph"): 0,
    ("preview_footer_overflow", "tw"): 1,
    ("preview_footer_overflow", "th"): 1,
    ("preview_footer_ok", "tw"): 1,
    ("preview_footer_ok", "th"): 1,
    ("status_loaded", "w"): 2,
    ("status_loaded", "h"): 2,
}

TRANSLATIONS: dict[str, dict[str, str]] = {
    "en": {
        "window_title": "KiCad PCB PDF Multiplier — Toner Transfer Layout Tool",
        "lbl_language": "🌐 Language:",
        # Group boxes
        "grp_source": "1. Source PCB File",
        "grp_crop": "2. Auto-Crop Circuit Detection",
        "grp_grid": "3. Paper & Grid Layout",
        "grp_options": "4. Toner Transfer Options",
        "grp_preview": "A4 Print Preview (100% True 1:1 Scale)",
        # Source file controls
        "drop_idle": "Drag & drop your PDF file here\nor select a file below",
        "drop_loaded": "📄 {name}\n(Source Page: {w} × {h} mm)",
        "btn_select_file": "Select PDF File...",
        # Auto-crop controls
        "chk_auto_crop": "Auto-Detect & Crop Circuit Area",
        "lbl_crop_pad": "Crop Padding:",
        "circuit_size_none": "Detected Size: -",
        "circuit_size_cropped": "Raw Board: {raw_w} × {raw_h} mm  |  Tile ({rot}°): {tw} × {th} mm",
        "circuit_size_full": "Full Page (No Crop): {tw} × {th} mm",
        # Paper & grid controls
        "lbl_paper_orient": "Paper Orientation:",
        "paper_portrait": "A4 Portrait (210 × 297 mm)",
        "paper_landscape": "A4 Landscape (297 × 210 mm)",
        "lbl_circuit_rot": "Board Rotation:",
        "rot_0": "0° (Original)",
        "rot_90": "90° Rotate",
        "rot_180": "180° Rotate",
        "rot_270": "270° Rotate",
        "btn_rotate_90": "↻ Rotate Board 90°",
        "tip_rotate_90": "Rotates the board by 90° on each click (0° → 90° → 180° → 270°)",
        "lbl_cols": "Columns (X):",
        "lbl_rows": "Rows (Y):",
        "btn_auto_fit": "Auto-Fit Max Copies to Page",
        "lbl_margin": "Page Margin:",
        "lbl_gap_x": "Gap X:",
        "lbl_gap_y": "Gap Y:",
        "chk_center": "Center Grid on Page",
        "tip_center": "When unchecked, boards align to the top-left margin so you can trim and reuse the blank paper below.",
        # Toner transfer & UI options
        "chk_mirror": "Mirror Horizontally (Top Layer)",
        "chk_cut_marks": "Add Cut Guide Lines",
        "chk_lava_anim": "✨ Neon Lava Background Animation",
        # Summary & export
        "summary_empty": "Load a PCB PDF file to begin",
        "summary_overflow": "⚠ Exceeds A4 Bounds! ({cols} × {rows} does not fit)\nMax fit in this orientation: {max_c} × {max_r} copies.",
        "summary_ok": "✓ Total {total} Copies ({cols} × {rows}, {rot}°) — 100% (1:1) Scale{tip}",
        "summary_rot_tip": "(Rotating 90° fits {alt_total} copies)",
        "btn_export_pdf": "Export Tiled PDF...",
        # Live A4 preview canvas
        "preview_orient_portrait": "A4 Portrait",
        "preview_orient_landscape": "A4 Landscape",
        "preview_header": "{orient} — {pw} × {ph} mm  •  Board Rotation: {rot}°",
        "preview_empty": "Preview Ready\n\nDrag & drop your KiCad PDF plot here\nor select a file from the left panel",
        "preview_drag_drop": "Drop PDF File Here",
        "preview_footer_overflow": "⚠ Page Bounds Exceeded! | Board: {tw} × {th} mm | Max Fit: {max_c} × {max_r}",
        "preview_footer_ok": "Single Board: {tw} × {th} mm  •  Grid: {cols} × {rows} ({total} Copies)  •  100% (1:1) Scale",
        "lbl_preview_hint": "Tip: Drag & drop a PDF anywhere in the window. Physical 1:1 PCB scale is strictly preserved.",
        # Status bar messages
        "status_loaded": "Loaded: {name} — Circuit auto-detected ({w} × {h} mm)",
        "status_rot_tip": "Tip: Click '↻ Rotate Board 90°' to fit {alt} copies instead of {cur} on the same sheet!",
        "status_autofit_done": "Auto-fitted maximum {cols} × {rows} = {total} boards on the sheet.",
        "status_saved": "Saved successfully: {path}",
        # Dialogs
        "dlg_info_title": "Information",
        "dlg_load_first": "Please load a PCB PDF file first.",
        "dlg_open_title": "Select Source PCB PDF or Image",
        "dlg_open_filter": "PDF and Image Files (*.pdf *.png *.jpg *.jpeg *.bmp);;PDF Files (*.pdf);;All Files (*.*)",
        "dlg_load_err_title": "File Load Error",
        "dlg_load_err_msg": "Could not open file:\n{path}\n\nError: {err}",
        "dlg_overflow_title": "Page Bounds Warning",
        "dlg_overflow_msg": (
            "The selected row/column layout exceeds the A4 margin or page boundary.\n"
            "Overflowing boards may be clipped when printed.\n\n"
            "Do you still want to export this PDF?"
        ),
        "dlg_save_title": "Save Tiled PCB PDF",
        "dlg_save_filter": "PDF File (*.pdf)",
        "dlg_save_err_title": "Export Error",
        "dlg_save_err_msg": "An error occurred while saving the PDF:\n{err}",
        "dlg_done_title": "Export Complete",
        "dlg_done_msg": (
            "Tiled PDF created successfully (100% vector 1:1 physical scale):\n{path}\n\n"
            "Would you like to open the generated PDF now?"
        ),
    },
    "tr": {
        "window_title": "KiCad PCB PDF Multiplier — Toner Transfer Dizilim Aracı",
        "lbl_language": "🌐 Dil:",
        # Group boxes
        "grp_source": "1. Kaynak PCB Dosyası",
        "grp_crop": "2. Otomatik Devre Yakalama (Auto-Crop)",
        "grp_grid": "3. Kağıt ve Grid Dizilimi",
        "grp_options": "4. Toner Transfer Seçenekleri",
        "grp_preview": "A4 Çıktı Önizlemesi (%100 Birebir 1:1 Ölçek)",
        # Source file controls
        "drop_idle": "PDF dosyasını buraya sürükleyip bırakın\nveya aşağıdan dosya seçin",
        "drop_loaded": "📄 {name}\n(Kaynak Sayfa: {w} × {h} mm)",
        "btn_select_file": "PDF Dosyası Seç...",
        # Auto-crop controls
        "chk_auto_crop": "Devreyi Otomatik Algıla ve Kırp",
        "lbl_crop_pad": "Kırpma Payı (Padding):",
        "circuit_size_none": "Algılanan Boyut: -",
        "circuit_size_cropped": "Saf Devre: {raw_w} × {raw_h} mm  |  Kutu ({rot}°): {tw} × {th} mm",
        "circuit_size_full": "Tam Sayfa (Kırpma Kapalı): {tw} × {th} mm",
        # Paper & grid controls
        "lbl_paper_orient": "Kağıt Yönü:",
        "paper_portrait": "A4 Dikey (210 × 297 mm)",
        "paper_landscape": "A4 Yatay (297 × 210 mm)",
        "lbl_circuit_rot": "Devre Yönü:",
        "rot_0": "0° (Orijinal)",
        "rot_90": "90° Döndür",
        "rot_180": "180° Döndür",
        "rot_270": "270° Döndür",
        "btn_rotate_90": "↻ Devreyi 90° Döndür",
        "tip_rotate_90": "Devreyi her tıklamada 90° döndürür (0° → 90° → 180° → 270°)",
        "lbl_cols": "Sütun (Yatay):",
        "lbl_rows": "Satır (Dikey):",
        "btn_auto_fit": "Kağıda Maksimum Sığdır (Otomatik)",
        "lbl_margin": "Kenar Boşluğu:",
        "lbl_gap_x": "Yatay (X):",
        "lbl_gap_y": "Dikey (Y):",
        "chk_center": "Dizilimi Sayfada Ortala",
        "tip_center": "Kapalı bırakılırsa devreler sol-üstten dizilir; kağıdın altındaki boş kısmı kesip tekrar kullanabilirsiniz.",
        # Toner transfer & UI options
        "chk_mirror": "Yatay Aynala (Mirror)",
        "chk_cut_marks": "Kesim Kılavuz Çizgileri Ekle",
        "chk_lava_anim": "✨ Neon Lava Arkaplan Animasyonu",
        # Summary & export
        "summary_empty": "Başlamak için bir PDF dosyası yükleyin",
        "summary_overflow": "⚠ A4 Sınırı Aşıldı! ({cols} × {rows} sığmıyor)\nBu yönde maksimum {max_c} × {max_r} adet sığar.",
        "summary_ok": "✓ Toplam {total} Adet ({cols} × {rows}, {rot}°) — %100 (1:1) Ölçek{tip}",
        "summary_rot_tip": "(90° döndürülürse {alt_total} adet sığabilir)",
        "btn_export_pdf": "Çıktıyı PDF Olarak Kaydet...",
        # Live A4 preview canvas
        "preview_orient_portrait": "A4 Dikey",
        "preview_orient_landscape": "A4 Yatay",
        "preview_header": "{orient} — {pw} × {ph} mm  •  Devre Yönü: {rot}°",
        "preview_empty": "Önizleme Hazır\n\nKiCad PDF çıktınızı buraya sürükleyin\nveya sol panelden dosya seçin",
        "preview_drag_drop": "PDF Dosyasını Buraya Bırakın",
        "preview_footer_overflow": "⚠ Kağıt Sınırı Aşıldı! | Tek Devre: {tw} × {th} mm | Maksimum Sığan: {max_c} × {max_r}",
        "preview_footer_ok": "Tek Devre: {tw} × {th} mm  •  Dizilim: {cols} × {rows} ({total} Kopya)  •  %100 (1:1) Ölçek",
        "lbl_preview_hint": "İpucu: PDF dosyasını pencerenin herhangi bir yerine sürükleyip bırakabilirsiniz. Devre ölçeği asla bozulmaz (1:1).",
        # Status bar messages
        "status_loaded": "Yüklendi: {name} — Devre otomatik algılandı ({w} × {h} mm)",
        "status_rot_tip": "İpucu: '↻ Devreyi 90° Döndür' ile aynı kağıda {cur} yerine {alt} adet sığar!",
        "status_autofit_done": "Kağıda maksimum {cols} × {rows} = {total} adet devre sığdırıldı.",
        "status_saved": "Başarıyla kaydedildi: {path}",
        # Dialogs
        "dlg_info_title": "Bilgi",
        "dlg_load_first": "Önce bir PCB PDF dosyası seçin.",
        "dlg_open_title": "Kaynak PCB PDF veya Görsel Seç",
        "dlg_open_filter": "PDF ve Görsel Dosyaları (*.pdf *.png *.jpg *.jpeg *.bmp);;PDF Dosyaları (*.pdf);;Tüm Dosyalar (*.*)",
        "dlg_load_err_title": "Dosya Yükleme Hatası",
        "dlg_load_err_msg": "Dosya açılamadı:\n{path}\n\nHata: {err}",
        "dlg_overflow_title": "Kağıt Sınırı Uyarısı",
        "dlg_overflow_msg": (
            "Seçtiğiniz satır/sütun dizilimi A4 kenar boşluğu veya sayfa sınırını aşıyor.\n"
            "Taşan devreler kesik çıkabilir.\n\n"
            "Yine de bu şekilde kaydetmek istiyor musunuz?"
        ),
        "dlg_save_title": "Çoğaltılmış PCB PDF'ini Kaydet",
        "dlg_save_filter": "PDF Dosyası (*.pdf)",
        "dlg_save_err_title": "Kaydetme Hatası",
        "dlg_save_err_msg": "PDF kaydedilirken hata oluştu:\n{err}",
        "dlg_done_title": "İşlem Tamamlandı",
        "dlg_done_msg": (
            "PDF başarıyla oluşturuldu (%100 vektörel 1:1 ölçek):\n{path}\n\n"
            "Oluşturulan PDF dosyasını şimdi açmak ister misiniz?"
        ),
    },
}


def tr(lang: str, key: str, **kwargs: Any) -> str:
    """
    Translates `key` into `lang` (falling back to DEFAULT_LANG="en", then `key`).
    Formats `{placeholder}` fields when keyword arguments are provided, safely
    handling both raw floats and pre-formatted strings.
    """
    lang_dict = TRANSLATIONS.get(lang) or TRANSLATIONS[DEFAULT_LANG]
    template = lang_dict.get(key)
    if template is None:
        template = TRANSLATIONS[DEFAULT_LANG].get(key, key)

    if not kwargs:
        return template

    formatted_kwargs: dict[str, Any] = {}
    for param_name, val in kwargs.items():
        if isinstance(val, float):
            decimals = _FLOAT_PRECISION.get((key, param_name))
            if decimals is not None:
                formatted_kwargs[param_name] = f"{val:.{decimals}f}"
            else:
                formatted_kwargs[param_name] = f"{val:.2f}".rstrip("0").rstrip(".")
        else:
            formatted_kwargs[param_name] = val

    if key == "summary_ok" and "tip" in formatted_kwargs:
        tip_str = str(formatted_kwargs["tip"]).strip()
        formatted_kwargs["tip"] = f"\n{tip_str}" if tip_str else ""

    return template.format(**formatted_kwargs)
