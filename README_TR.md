🇬🇧 [English (README.md)](README.md) | 🇹🇷 **Türkçe**

<p align="center">
  <img src="app_icon.png" alt="KiCad PCB PDF Multiplier Logo" width="112" />
</p>

<h1 align="center">KiCad PCB PDF Multiplier — Toner Transfer Dizilim Aracı</h1>

<p align="center">
  KiCad ve diğer EDA yazılımlarından alınan tekli PCB PDF çizimlerini <b>%100 vektörel kalitede ve birebir (1:1) fiziksel ölçeği asla bozmadan</b> otomatik kırpıp A4 sayfasına çoğaltan masaüstü uygulaması.
</p>

![KiCad PDF Plot Multiplier Preview](docs/screenshot.png)

---

## 🎯 Hangi Sorunu Çözer?

Evde **toner transfer (ütüleme / laminasyon)** veya **UV pozlama (asetat film)** yöntemiyle PCB üretirken KiCad, küçük bir devreyi bile koca bir A4 PDF sayfasının ortasında geniş boşluklarla dışa aktarır.

- Tek bir küçük devre için tam sayfa kuşe/transfer kağıdı veya asetat harcamak ciddi malzeme israfına yol açar.
- PDF dosyasını görsel düzenleyicilerde elle kırpıp çoğaltmaya çalışmak ise hem vektörel keskinliği bozar (pikselleştirir) hem de en ufak ölçek kaymasında (`%96` / *"Sayfaya Sığdır"* hatası) entegre bacak aralıklarının (`2.54 mm` / `1.27 mm` / `0.5 mm`) kaymasına neden olur.

**KiCad PCB PDF Multiplier**, PDF çıktınızı sürükleyip bıraktığınız anda boş kağıt kenarlarını otomatik algılayıp atar, devreyi A4 kağıdına istediğiniz satır/sütun düzeninde yerleştirir ve **%100 vektörel, milimetrik 1:1 fiziksel ölçekli** baskıya hazır PDF üretir.

---

## ✨ Öne Çıkan Özellikler

- **Hibrit Piksel + Vektör Otomatik Kırpma (Auto-Crop):** Kaynak PDF'teki boş A4 kenarlarını vektör çizim/yazı analizi ve yüksek DPI piksel doğrulamasıyla milimetrik olarak temizler; devre etrafına ayarlanabilir **Kırpma Payı (`mm`)** ekler.
- **%100 Birebir (`1:1`) Vektörel Ölçek Garantisi:** PyMuPDF vektörel sayfa kırpma (`show_pdf_page`) altyapısı sayesinde hiçbir pikselleşme, çözünürlük kaybı veya fiziksel ölçü bozulması yaşanmaz.
- **Canlı A4 Önizleme & Akıllı Otomatik Sığdırma:**
  - **A4 Dikey (`210 × 297 mm`)** ve **A4 Yatay (`297 × 210 mm`)** kağıt desteği.
  - **Kağıda Maksimum Sığdır** butonu ile belirlediğiniz kenar boşluğu ve X/Y aralıklarına göre maksimum kopya sayısını tek tıkla hesaplar; sayfa sınırını aşan dizilimlerde anında görsel taşma uyarısı verir.
  - **Dizilimi Sayfada Ortala** seçeneği — kapatıldığında devreleri sol-üstten hizalayarak sayfanın altındaki boş kalan transfer kağıdını kesip tekrar kullanabilmenizi sağlar.
- **4 Yönlü Hızlı Devre Döndürme (`0° / 90° / 180° / 270°`):** Tek tıkla (`↻ Devreyi 90° Döndür`) devreyi döndürerek aynı A4 sayfasına daha fazla kopya sığdırma imkanı sunar; `90°` döndürmek daha çok devre sığdırıyorsa otomatik ipucu gösterir.
- **Toner Transfer Seçenekleri:**
  - **Yatay Aynala (Mirror):** Üst bakır katmanı (*F.Cu*) baskıları için vektörel yatay aynalama.
  - **Kesim Kılavuz Çizgileri:** Devrelerin arasına ince kesikli makas/giyotin kılavuz çizgileri ekleme.
- **Canlı Çift Dil Desteği (`🇬🇧 English` / `🇹🇷 Türkçe`):** Uygulama içindeki dil seçici ile yüklü PDF veya ayarlarınız kaybolmadan tek tıkla İngilizce ve Türkçe arasında anında geçiş yapabilirsiniz.
- **Düşük CPU Tüketimli Cyberpunk / Vaporwave Arayüz:** Yarı saydam koyu cam (*frosted dark-glass*) kontrol panelleri, bakır yolları net incelemek için saf beyaz A4 önizleme kağıdı ve arkaplanda gerçek zamanlı prosedürel **Neon Lav Lambası** animasyonu (`NumPy`, `<3 ms/kare`, istenildiğinde tek tıkla duraklatılabilir).
- **Sürükle & Bırak (Drag & Drop):** `.pdf` vektör çıktılarını (veya `.png`, `.jpg`, `.jpeg`, `.bmp` görsellerini) pencerenin herhangi bir yerine bırakarak anında açabilirsiniz.

---

## 🚀 Kaynak Koddan Çalıştırma (Python)

Gereksinimler: **Python 3.10+**

```powershell
# 1. Depoyu klonlayın
git clone https://github.com/serdarcakmak0/Kicad_PDF_Plot_Multiplier.git
cd Kicad_PDF_Plot_Multiplier

# 2. Sanal ortam oluşturun ve etkinleştirin
python -m venv .venv
.venv\Scripts\activate

# 3. Bağımlılıkları yükleyin
pip install -r requirements.txt

# 4. Uygulamayı başlatın
python mainwindow.py
```

> **🖨️ Yazdırma İpucu:** Oluşturulan PDF dosyasını yazdırırken PDF okuyucunuzda mutlaka **Gerçek Boyut / Ölçek: %100 (Actual Size)** seçeneğini işaretleyin (*"Sayfaya Sığdır / Fit to Page"* seçmeyin).

---

## 🛠️ Qt Creator ile Açma ve Düzenleme

Proje, **Qt Creator (PySide6)** proje yapısıyla tam uyumludur:

1. **Qt Creator**'ı açın ve proje dosyası olarak [`pyproject.toml`](pyproject.toml) dosyasını seçin.
2. [`form.ui`](form.ui) tamamen standart Qt Widgets bileşenlerinden oluşur ve doğrudan **Qt Designer** ile görsel olarak düzenlenebilir.
3. `form.ui` üzerinde değişiklik yaptığınızda `mainwindow.py` açılışta `pyside6-uic` ile `ui_form.py` dosyasını otomatik günceller (veya `pyside6-project build` komutunu çalıştırabilirsiniz).

---

## 📦 Kurulumsuz Hızlı Windows `.exe` (`--onedir`)

### Hazır Sürümü İndirme (GitHub Releases)
Python kurmadan doğrudan çalıştırmak için [**GitHub Releases**](https://github.com/serdarcakmak0/Kicad_PDF_Plot_Multiplier/releases) sayfasından hazır Windows paketini indirip `PCB_Multiplier.exe` dosyasını çalıştırabilirsiniz.

### Kaynak Koddan `.exe` Derleme (`build_exe.bat`)
Tek dosyalı (`--onefile`) PyInstaller paketleri her açılışta `%TEMP%` klasörüne ~120 MB dosya çıkarttığı için yavaş açılır. Bu projede gereksiz Qt modüllerinden arındırılmış, **1 saniyenin altında açılan `--onedir`** mimarisi kullanılmaktadır:

```powershell
# Sanal ortamınızda PyInstaller yüklü değilse yükleyin:
pip install pyinstaller

# Hızlı --onedir derlemesini başlatın:
build_exe.bat
```

Derleme tamamlandığında çalıştırılabilir uygulama şu dizinde oluşturulur:
`dist\PCB_Multiplier\PCB_Multiplier.exe`

---

## 📁 Proje Dosya Yapısı

| Dosya | Açıklama |
| :--- | :--- |
| `mainwindow.py` | Ana pencere kontrolcüsü, sinyal bağlantıları, dil geçişi ve PDF dışa aktarma akışı |
| `pcb_engine.py` | Hibrit piksel+vektör devre algılama (Auto-Crop), A4 yerleşim hesabı ve 1:1 vektör PDF motoru |
| `preview_widget.py` | Canlı ölçekli A4 kağıt önizleme, taşma kontrolü, kesim kılavuzları ve sürükle-bırak bileşeni |
| `i18n.py` | İngilizce (`en`) ve Türkçe (`tr`) PCB/EDA çeviri sözlüğü ve biçimlendirme yardımcısı |
| `lava_background.py` | NumPy tabanlı düşük CPU tüketimli prosedürel Neon Lav Lambası arkaplan motoru |
| `cyber_theme.py` | Göz yormayan koyu cam Cyberpunk / Vaporwave Qt stil şablonu (QSS) |
| `form.ui` / `ui_form.py` | Qt Designer arayüz tasarımı ve derlenmiş PySide6 arayüz sınıfı |
| `pyproject.toml` | Qt Creator / `pyside6-project` proje yapılandırma dosyası |
| `build_exe.bat` | Hızlı `--onedir` PyInstaller Windows `.exe` derleme ve sadeleştirme betiği |
| `README.md` | İngilizce ana dokümantasyon ([English Documentation](README.md)) |
