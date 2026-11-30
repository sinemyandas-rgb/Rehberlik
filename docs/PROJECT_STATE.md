# Güncel Proje Durumu (Project State)

**Son Güncelleme:** 2026-11-30  
**Proje Sahibi:** Sinem (İlkokul Rehber Öğretmeni)  
**Hedef:** İlkokul rehberlik panolarını A4 kes-birleştir baskı (PDF) olarak üretmek, Instagram'da (Reels & Carousel) tanıtmak ve Shopier'da dijital ürün olarak satmak.

## Tamamlanan Kurulumlar

- [x] **Yüklü Skill'ler:**
  - `remotion-best-practices` (Resmî Remotion v4.0.548 skill paketi — video/Reels üretimi)
  - `rehberlik-pano-a4` (İlkokul rehberlik panosu tasarım ve A4 kes-birleştir 300 DPI PDF standartları)
  - `rehberlik-instagram-shopier` (Instagram Reels/Carousel senaryoları ve Shopier dijital ürün paketi)
  - `rehberlik-proje-hafiza` (GitHub proje hafızası & Google Drive arşivleme protokolü)
- [x] **GitHub Altyapısı (`sinemyandas-rgb/Rehberlik`):**
  - Proje hafıza dokümanları (`PROJECT_STATE.md`, `DECISIONS.md`, `WORKFLOWS.md`, `BRAND_GUIDE.md`, `CATALOG.md`)
  - A4 Kes-Birleştir PDF oluşturucu (`tools/pano-builder/slice_a4.py`)
  - Filigranlı önizleme oluşturucu (`tools/pano-builder/create_watermark.py`)
  - Shopier & Instagram metin şablonları (`templates/`)

## Bekleyen Adımlar (Sıradaki İşler)

1. [ ] **Google Drive bağlantısını aktifleştirme:** Görsel, PDF ve videoları doğrudan Drive'a yükleyebilmek için `gdrive` eklentisini bağlamak ve `Rehberlik_Atolye/` klasör yapısını oluşturmak.
2. [ ] **Marka kimliğini netleştirme (`docs/BRAND_GUIDE.md`):** Instagram & Shopier hesap adı, filigran metni, tercih edilen pano tarzı (pastel / canlı / çizgi karakter) ve standart A4 boyutu (örn. 3x2 = 6 A4 veya 3x3 = 9 A4).
3. [ ] **İlk Rehberlik Panosunu Üretme:** İlk konu seçimi → Pano görseli + A4 Kes-Birleştir PDF → Mockup → Remotion ile ilk Instagram Reels tanıtım videosu → Shopier listeleme metni.
4. [ ] **Remotion Video Stüdyosu Şablonu:** `video-studio/` içinde yeniden kullanılabilir "A4'ten Panoya Dönüşüm Reels Şablonu" kurulumu.
