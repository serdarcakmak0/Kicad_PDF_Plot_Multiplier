# KiCad PDF Plot Multiplier

[English](README.md) | Türkçe

Evde toner transfer yöntemiyle PCB basarken kağıttan tasarruf etmek için tek bir KiCad PDF çıktısını birebir (1:1) vektörel ölçekte A4 sayfaya çoğaltan masaüstü aracı. Devreyi PDF içinden otomatik algılayıp kırpar, manuel kırpma gerektirmez.

![Önizleme](docs/screenshot.png)

## Özellikler

- KiCad PDF çıktısındaki dikdörtgen devreyi otomatik algılar ve kırpar (ayarlanabilir kenar payı).
- Devreyi 1:1 gerçek fiziksel ölçeğini ve vektörel kalitesini bozmadan A4 (dikey veya yatay) sayfaya dizer.
- Satır/sütun sayısı (otomatik maksimum sığdırma), kenar boşluğu, X/Y aralıkları, sayfa ortalama, devre döndürme (0° / 90° / 180° / 270°), yatay aynalama ve isteğe bağlı kesim kılavuz çizgileri.
- Sürükle-bırak dosya yükleme ve canlı A4 önizleme.
- İngilizce ve Türkçe arayüz desteği.

## İndirme (Windows)

Python kurulu olmayan bilgisayarlarda doğrudan çalıştırmak için **Releases** bölümünden indirebilirsiniz (64-bit Windows 10/11):

- **Hızlı Klasör (`PCB_Multiplier_v1.0_Windows_FastFolder.zip`)**: Arşivden çıkarıp `PCB_Multiplier\PCB_Multiplier.exe` dosyasını çalıştırın (~1 saniyede açılır).
- **Tek Dosya (`PCB_Multiplier_v1.0_Portable_SingleFile.exe`)**: Tek taşınabilir `.exe` dosyası (açılışta geçici klasöre çıkardığı için birkaç saniye bekler).

*Not: Dosya imzasız olduğu için ilk açılışta Windows SmartScreen uyarısı çıkabilir (Ek bilgi -> Yine de çalıştır).*

## Kaynak koddan çalıştırma

Python 3.10+ gerektirir.

```bash
pip install -r requirements.txt
python mainwindow.py
```

Qt Creator ile açmak için `pyproject.toml` dosyasını seçin. Klasörlü Windows `.exe` sürümünü tekrar derlemek için `build_exe.bat` dosyasını çalıştırın.
