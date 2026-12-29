# Test Notları (TEST_NOTLARI.md)

Bu belge, **KodPusula** uygulaması üzerinde gerçek Flask sunucusu ve Headless Chrome kullanılarak yürütülen **T1–T9** doğrulama testlerinin sonuçlarını içerir.

- **Test Tarihi:** 29.12.2026
- **Test Ortamı:** Python 3 + Flask (`http://127.0.0.1:5000`), SQLite (`data/site.db`), Google Chrome (Headless CDP, masaüstü `1280×900` / `1280×800` / `1280×1083` ve mobil `390×844`)

---

## T1–T9 Test Sonuçları Tablosu

| No | Test Girdisi | Beklenen Sonuç | Gerçekleşen Sonuç | Karar | Ekran Görüntüsü |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **T1** | `/icerikler` arama kutusuna bir başlığın ayırt edici bölümü olarak `asistan` yazıldı (ek olarak yalnızca başlıkta arama doğrulaması için sadece açıklamada geçen `eklenti` denendi). | Yalnızca başlığında eşleşme bulunan kartlar görünür; sonuç sayacı eşleşen kart sayısına eşittir. | Yalnızca `NotebookLM – Öğrenme Asistanı` kartı listelendi, sayaç `1 içerik gösteriliyor` oldu (`GitHub Copilot` kartının Kullanım Alanı `Kod Asistanı` olmasına rağmen gelmedi; `eklenti` aramasında `0` kart döndü). | **Geçti** | `screenshots/02_normal_arama.png` |
| **T2** | Harf büyüklüğü değiştirilip baş ve sona boşluk eklenerek sırasıyla `  ÖĞRENME  `, `  çİzİm  ` ve `  İLİŞKİLİ  ` yazıldı. | Aynı başlıklar harf büyüklüğü ve kenar boşluklarından etkilenmeden eşleşir. | Üç aramada da sırasıyla `NotebookLM – Öğrenme Asistanı`, `Excalidraw – Çizim Tahtası` ve `Obsidian – İlişkili Notlar` kartları birebir eşleşti (her birinde sayaç `1`). | **Geçti** | — |
| **T3** | Hiçbir başlıkta bulunmayan `xyz123yok` ifadesi yazıldı. | Sonuç sayacı `0` olur ve boş sonuç mesajı görünür. | Ekranda `0` kart kaldı, sayaç `0 içerik gösteriliyor` oldu ve `"Aradığınız başlıkla eşleşen bir içerik bulunamadı."` mesaj kutusu göründü. | **Geçti** | `screenshots/03_bos_sonuc.png` |
| **T4** | Önce `Temizle` düğmesine basıldı; ardından arama kutusuna yalnızca boşluk (`   `) yazıldı. | Her iki durumda da tüm kartlar görünür ve boş sonuç mesajı gizlenir. | `Temizle` sonrası kutu boşaldı, `8` kartın tamamı göründü ve odak `#arama-kutusu` alanına geçti; yalnızca `   ` yazıldığında da `8` kart ve `8 içerik gösteriliyor` sayacı korundu, boş sonuç gizli kaldı. | **Geçti** | — |
| **T5** | 4 sayfanın (`/`, `/icerikler`, `/ekle`, `/hakkinda`) her birindeki ortak menü bağlantıları (`Ana Sayfa`, `İçerikler`, `Ekle`, `Hakkında`) kontrol edilip tıklanarak gezildi. | Bağlantılar her sayfada aynıdır, doğru sayfalara gider ve aktif sayfa işaretlenir. | 4 sayfada da üst menü birebir aynı bulundu, tıklamalar doğru rotalara yönlendirdi ve `aria-current="page"` her sayfada aktif bağlantıyı doğru işaretledi. | **Geçti** | `screenshots/01_ana_sayfa.png` |
| **T6** | Görünüm genişliği `390×844` px'e getirildi; 4 sayfada yatay taşma ölçüldü ve `/icerikler` sayfasında `Tab` tuşuyla klavye gezintisi yapıldı. | Yatay taşma olmaz (`scrollWidth <= innerWidth`); arama kutusu ve `Temizle` düğmesine klavyeyle ulaşılır. | Tüm 4 sayfada `innerWidth = 390` ve `scrollWidth = 390` (`0` taşan öğe) ölçüldü; `Tab` gezintisi sırasıyla `KodPusula → Ana Sayfa → İçerikler → Ekle → Hakkında → arama-kutusu → temizle-btn` şeklinde klavyeyle ulaştı. | **Geçti** | `screenshots/05_mobil_390px.png` |
| **T7** | `/ekle` formundan Başlık: `Insomnia – API İstemcisi`, Kullanım Alanı: `API Testi`, Açıklama: `REST isteklerini düzenlemek için hafif istemci.` kaydı gönderildi; ardından `/icerikler` sayfası açılıp yenilendi. | Kayıt SQLite'a yazılır, önizleme kartı görünür ve sayfa yenilendikten sonra kart listede kalıcı olarak görünür. | `"Yeni içerik başarıyla kaydedildi."` mesajı ve form altında `"Son Eklenen İçerik"` önizleme kartı göründü; `/icerikler` yenilendikten sonra toplam `9` kayıt ve `Insomnia – API İstemcisi` kartı en üstte kalıcı olarak listelendi. *(Test tamamlandıktan sonra bu deneme kaydı veritabanından temizlenerek `data/site.db` 8 temiz kayıtla bırakıldı.)* | **Geçti** | `screenshots/04_ekle_ve_yeni_kart.png` |
| **T8** | Çalışan Flask sunucu süreci sonlandırıldı (`5000` portunun kapandığı doğrulandı) ve sunucu sıfırdan yeniden başlatıldı; `/icerikler` yeniden açıldı. | Önceki tüm kayıtlar SQLite veritabanından eksiksiz olarak yeniden gelir. | Sunucu kapatılıp yeniden başlatıldıktan sonra `/icerikler` ve `GET /api/icerikler` önceki `9` kaydın tamamını (`Insomnia – API İstemcisi` dâhil) SQLite'tan eksiksiz geri getirdi. | **Geçti** | — |
| **T9** | `/ekle` sayfasında başlık alanı yalnızca boşluk (`   `) bırakılarak gönderildi; ek olarak doğrudan `POST /api/icerikler` ucuna boş başlıkla istek atıldı. | Yeni kayıt oluşmaz; kullanıcıya hata mesajı görünür ve API HTTP `400` döndürür. | Formda kırmızı `"Başlık alanı zorunludur."` hata mesajı göründü, API HTTP `400` döndürdü ve veritabanındaki kayıt sayısı `9` olarak sabit kaldı (yeni kayıt oluşmadı). | **Geçti** | — |

---

## Kaydedilen Ekran Görüntüleri

1. `screenshots/01_ana_sayfa.png` — Ana Sayfa (`1280×900`), yenilenen iki sütunlu hero düzeni, dinamik toplam içerik sayısı (`8`) ve ortak üst menü.
2. `screenshots/02_normal_arama.png` — İçerikler sayfasında `asistan` araması (**T1**), `1 içerik gösteriliyor` sayacı ve eşleşen kart.
3. `screenshots/03_bos_sonuc.png` — İçerikler sayfasında `xyz123yok` araması (**T3**), `0 içerik gösteriliyor` sayacı ve boş sonuç mesajı.
4. `screenshots/04_ekle_ve_yeni_kart.png` — Ekle formu, başarı bildirimi ve form altında `"Son Eklenen İçerik"` önizleme kartı (**T7**).
5. `screenshots/05_mobil_390px.png` — İçerikler sayfasının `390×844` mobil görünümü (**T6**), tek sütun kartlar ve sıfır yatay taşma.

---

## Test Sonrası Temizlik Notu

T7 ve T8 kalıcılık testleri başarıyla doğrulandıktan sonra deneme amacıyla eklenen `Insomnia – API İstemcisi` kaydı veritabanından silinmiş, `data/site.db` başlangıçtaki temiz **8 örnek kayıt** ile bırakılmıştır. Geçici test betikleri sistem geçici klasöründen (`$env:TEMP`) kaldırılmış ve `5000` portu serbest bırakılmıştır.

Ana Sayfa tasarımı yenilendikten sonra (`templates/index.html` ve `static/style.css` içindeki `home-` sınıfları) **T5** (4 sayfada ortak menü ve `aria-current="page"`) ile **T6** (`390×844` mobil genişlikte yeni Ana Sayfa dâhil 4 sayfanın tamamında `scrollWidth = 390`, `0` yatay taşma ve `Tab` klavye gezintisi) kontrolleri yeniden doğrulanmış ve sonuçların geçerliliğini koruduğu teyit edilmiştir.
