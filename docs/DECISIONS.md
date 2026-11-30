# Alınan Kararlar (Decision Log)

Bu dosya, işin işleyişi, teknik altyapı, tasarım ve satış süreçleriyle ilgili alınan tüm kalıcı kararları tarih sırasıyla kaydeder. Yeni bir konuşmaya geçildiğinde aynı kararlar tekrar sorulmaz, doğrudan uygulanır.

---

## 2026-11-30 — Temel Mimari ve İş Akışı Kararları

### K-001: Proje Odağı — İlkokul Rehberlik Panoları (A4 Kes-Birleştir)
- **Karar:** Tüm içerik ve üretim hattı, ilkokul (1–4. sınıf) öğrencilerine yönelik rehberlik panoları (duygular, empati, akran nezaketi, özgüven, değerler, belirli gün/haftalar vb.) üzerine odaklanır.
- **Format:** Standart okul/ev A4 yazıcılarıyla basılıp kesilerek birleştirilebilen 300 DPI PDF panolar.

### K-002: GitHub (Hafıza + Kod) ve Google Drive (Medya Arşivi) Ayrımı
- **Karar:**
  - **GitHub (`sinemyandas-rgb/Rehberlik`):** Alınan kararlar, proje durumu, ürün kataloğu, şablonlar, A4 bölme scriptleri ve Remotion video kodları burada tutulur.
  - **Google Drive (`Rehberlik_Atolye/`):** Büyük boyutlu çıktılar (300 DPI satış PDF'leri, tam çözünürlüklü pano görselleri, mockup'lar ve render edilmiş MP4 Reels videoları) Drive'a yüklenir; linkleri `docs/CATALOG.md` dosyasına işlenir.
- **Gerekçe:** GitHub reposu hızlı ve temiz kalır; Sinem telefonundan/bilgisayarından Drive üzerinden tüm baskı PDF'lerine ve Instagram videolarına anında erişebilir.

### K-003: Video Üretim Altyapısı Olarak Remotion
- **Karar:** Instagram Reels ve Shopier pano tanıtım videoları, React tabanlı programatik video aracı **Remotion** ile tekrar kullanılabilir şablonlar üzerinden üretilecektir. Resmî `remotion-best-practices` skill'i sisteme yüklendi.
- **Gerekçe:** Her yeni pano için sadece görselleri ve metni değiştirerek dakikalar içinde aynı marka kalitesinde yeni Reels videosu çıkarılabilir.

### K-004: A4 Kes-Birleştir Baskı Standardı
- **Karar:** Üretilen her A4 kes-birleştir PDF dosyasında şu standartlar bulunur:
  - 300 DPI baskı çözünürlüğü
  - 1. sayfada **Pano Yerleşim Haritası** ve yazdırma talimatı (`%100 Gerçek Boyut`)
  - Her A4 sayfasında kenar güvenlik payı (`10 mm`), yapıştırma payı (`12 mm`), kesikli kesim çizgileri ve konum etiketi (`Satır X - Sütun Y`)
- **Gerekçe:** Satın alan rehber ve sınıf öğretmenlerinin hiç zorlanmadan panoyu kesip yapıştırabilmesi (Shopier'da yüksek memnuniyet ve 5 yıldızlı yorum için kritik).

### K-005: Satış Dosyası vs. Sosyal Medya Önizlemesi Güvenliği
- **Karar:** Instagram ve Shopier galerisinde paylaşılan tam pano görselleri her zaman filigranlı veya okul panosu mockup'ı içinde sunulur; filigransız 300 DPI PDF yalnızca Shopier'dan satın alma sonrası teslim edilir.
