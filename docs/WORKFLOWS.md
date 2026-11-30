# İş Akışları (Workflows)

Bir ilkokul rehberlik panosunun fikirden Instagram Reels paylaşımına ve Shopier satışına kadar olan standart üretim süreci:

## 1. Pano Fikri ve İçerik Tasarımı
1. Konu ve sınıf düzeyi belirlenir (örn. *Duygularım ve Ben*, *Akran Nezaketi*, *Sınırlarım ve Güvenliğim*, *23 Nisan / İlköğretim Haftası / Okula Uyum* vb.).
2. İlkokul düzeyine uygun, pozitif ve kısa Türkçe metinler hazırlanır.
3. Pano düzeni ve A4 boyutu seçilir:
   - **2×2 (4 A4)** — Kapı / küçük pano (~40 × 56 cm)
   - **3×2 (6 A4)** — Orta boy yatay rehberlik panosu (~60 × 56 cm)
   - **3×3 (9 A4)** — Büyük pano (~60 × 84 cm)
   - **4×3 (12 A4)** — Geniş koridor panosu (~80 × 84 cm)

## 2. Görsel Üretim ve A4 Kes-Birleştir PDF Hazırlama
1. Yüksek çözünürlüklü tam pano görseli hazırlanır (Türkçe karakterler ve yazım hatasız doğrulanır).
2. `tools/pano-builder/slice_a4.py` ile otomatik olarak 300 DPI A4 Kes-Birleştir PDF üretilir:
   - Sayfa 1: Montaj / birleştirme kılavuzu ve küçük yerleşim şeması
   - Sayfa 2..N: Kesim çizgili, yapıştırma paylı ve numaralı A4 baskı sayfaları
3. `tools/pano-builder/create_watermark.py` ile Instagram ve Shopier galerisi için filigranlı önizleme üretilir.
4. Okul/mantar pano üzerinde gerçekçi görünüm (mockup) hazırlanır.

## 3. Remotion ile Instagram Reels Videosu
1. `video-studio/` içindeki Remotion şablonuna yeni panonun görseli, başlığı, A4 sayısı ve kısa fayda cümleleri girilir.
2. `1080×1920` (9:16, 30 fps, ~15 sn) Reels videosu render edilir:
   - Kanca → A4 parçalarının birleşerek panoya dönüşümü → Detay yakın çekim → Shopier CTA.

## 4. Shopier & Instagram Yayın Paketi
1. `templates/shopier-urun-sablonu.md` üzerinden ürüne özel başlık, açıklama ve teknik detaylar hazırlanır.
2. `templates/instagram-paylasim-sablonu.md` üzerinden Reels/Carousel açıklama metni ve hashtag seti hazırlanır.

## 5. Google Drive Arşivleme ve GitHub Kaydı
1. Tüm ağır dosyalar Google Drive'daki `Rehberlik_Atolye/01_Panolar/<YYYY-MM>_<pano-slug>/` klasörüne yüklenir.
2. `docs/CATALOG.md` ve `docs/PROJECT_STATE.md` güncellenip GitHub'a push edilir.
