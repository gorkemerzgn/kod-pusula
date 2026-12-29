# KodPusula

**KodPusula**, kodlama, tasarım, diyagram çizimi, API testi ve not alma gibi işlerde kullanılan faydalı yazılım ve yapay zekâ araçlarını bir araya getiren, SQLite veritabanlı ve dinamik kişisel web sitesidir.

- **Hedef Kitle:** Çalışma hızını artırmak isteyen yazılım öğrencileri ve yeni başlayan geliştiriciler.
- **GitHub Deposu:** https://github.com/gorkemerzgn/kod-pusula

---

## Kullanılan Teknolojiler

- **Arka Yüz:** Python 3, Flask (`Flask==3.1.3`), SQLite (`sqlite3`)
- **Ön Yüz:** Semantik HTML5, ortak CSS3 (`static/style.css`), çerçevesiz JavaScript (`static/script.js`)
- **Not:** Giriş sistemi (login), kullanıcı hesabı veya harici servis/CDN gerektirmez; çevrimdışı ortamda da eksiksiz çalışır.

---

## Proje Yapısı

```text
25015221024_GORKEM_EROZGUN/
├── app.py                  # Flask sayfa rotaları ve REST API uçları
├── schema.sql              # SQLite icerik tablosu şeması
├── seed.py                 # Veritabanını 8 örnek kayıtla sıfırdan oluşturan betik
├── requirements.txt        # Python bağımlılıkları (Flask)
├── data/                   # SQLite veritabanı klasörü (site.db seed.py ile üretilir)
├── templates/
│   ├── base.html           # Ortak şablon ve 4 bağlantılı üst menü
│   ├── index.html          # Ana Sayfa (dinamik toplam içerik sayısı ile)
│   ├── icerikler.html      # Canlı başlık araması ve dinamik kart listesi
│   ├── ekle.html           # Yeni içerik ekleme formu ve son eklenen önizlemesi
│   └── hakkinda.html       # Konu gerekçesi, ziyaretçi faydası ve teknoloji özeti
├── static/
│   ├── style.css           # Açık tema, lacivert+mavi palet, 390 px mobil ve klavye erişimi
│   └── script.js           # Tek seferlik API çekimi, başlık filtresi ve form gönderimi
├── screenshots/            # Doğrulama ekran görüntüleri (01–05)
├── README.md               # Proje dokümantasyonu ve kurulum adımları
├── AI_NOTLARI.md           # Tam metin yapay zekâ prompt kayıtları ve kod açıklamaları
└── TEST_NOTLARI.md         # T1–T9 test sonuçları
```

---

## Veritabanı Politikası

`data/site.db` dosyası Git deposunda **tutulmaz** (`.gitignore` ile hariç tutulmuştur). Veritabanı, kurulum aşamasında `seed.py` çalıştırılarak sıfırdan oluşturulur ve 8 özgün örnek kayıtla doldurulur. `seed.py` birden fazla kez çalıştırıldığında mevcut kayıtları korur, tekrar ekleme yapmaz. Ayrıca `app.py` açıldığında `data/` klasörü veya `icerik` tablosu yoksa `schema.sql` dosyasını okuyarak otomatik olarak oluşturur.

---

## Sıfırdan Kurulum ve Çalıştırma

### 1. Depoyu indirin ve proje klasörüne geçin

```bash
git clone https://github.com/gorkemerzgn/kod-pusula.git
cd kod-pusula
```

### 2. Sanal ortam (`.venv`) oluşturun ve etkinleştirin

**Windows (PowerShell):**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Bağımlılıkları kurun

```bash
pip install -r requirements.txt
```

### 4. SQLite veritabanını örnek kayıtlarla oluşturun

```bash
python seed.py
```

### 5. Flask uygulamasını başlatın

```bash
python app.py
```

Uygulama varsayılan olarak `http://127.0.0.1:5000` adresinde çalışır.

---

## Sayfalar ve İşlevler

Ortak üst menü tüm sayfalarda aynıdır: **Ana Sayfa · İçerikler · Ekle · Hakkında**

| Sayfa | Rota | Açıklama |
| :--- | :--- | :--- |
| Ana Sayfa | `/` | Site adı, hedef kitle, kısa tanıtım, SQLite'taki dinamik toplam içerik sayısı ve İçerikler bağlantısı |
| İçerikler | `/icerikler` | API'den bir kez çekilen kartlar, yalnızca başlıkta çalışan Türkçe duyarlı canlı arama, sayaç, boş sonuç mesajı ve Temizle düğmesi |
| Ekle | `/ekle` | Başlık (zorunlu), Kullanım Alanı ve Açıklama formu; kalıcı SQLite kaydı ve form altında "Son Eklenen İçerik" önizleme kartı |
| Hakkında | `/hakkinda` | Konuyu seçme gerekçesi, sitenin ziyaretçiye faydası, kullanılan teknolojiler ve ders bilgisi |

---

## Veritabanı Şeması (`schema.sql`)

```sql
CREATE TABLE IF NOT EXISTS icerik (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    baslik TEXT NOT NULL,
    aciklama TEXT NOT NULL,
    bilgi TEXT,
    olusturma TEXT DEFAULT CURRENT_TIMESTAMP
);
```

- `id`: Otomatik artan birincil anahtar.
- `baslik`: Aracın adı / başlığı (zorunlu alan, boş bırakılamaz).
- `aciklama`: Aracın kısa tanıtımı (boş gönderilirse `""` olarak saklanır).
- `bilgi`: Konuya özgü **Kullanım Alanı** etiketi (ör. *Kod Asistanı*, *Tasarım*, *Not Alma*).
- `olusturma`: Kaydın oluşturulma zaman damgası (UTC).

---

## REST API Uçları

### `GET /api/icerikler`
Veritabanındaki tüm içerik kayıtlarını en yeni kayıt en üstte olacak şekilde (`ORDER BY id DESC`) JSON dizisi olarak döndürür.

- **Başarılı Yanıt (`200 OK`):**
```json
[
  {
    "id": 8,
    "baslik": "BTK Akademi – Türkçe Eğitim",
    "aciklama": "Programlama, web geliştirme ve yapay zekâ alanlarında ücretsiz Türkçe video dersler ve uygulamalı eğitim içerikleri sunan platform.",
    "bilgi": "Öğrenme Kaynağı",
    "olusturma": "2026-12-29 16:28:10"
  }
]
```

### `POST /api/icerikler`
Yeni bir içerik kaydı oluşturur ve SQLite veritabanına yazar. Gönderilen metin alanları `strip()` ile temizlenir.

- **İstek Gövdesi (`application/json`):**
```json
{
  "baslik": "Insomnia – API İstemcisi",
  "aciklama": "REST isteklerini düzenlemek için hafif istemci.",
  "bilgi": "API Testi"
}
```
- **Başarılı Yanıt (`201 Created`):** Eklenen kaydın `id`, `baslik`, `aciklama`, `bilgi` ve `olusturma` alanlarını içeren JSON nesnesi.
- **Hata Yanıtı (`400 Bad Request`):** JSON geçersizse veya `baslik` eksik/boşsa kayıt oluşturulmaz ve şu yanıt döner:
```json
{
  "hata": "Başlık alanı zorunludur."
}
```

---

## Diğer Proje Belgeleri

- Yapay zekâ prompt kayıtları ve kod açıklamaları: [`AI_NOTLARI.md`](AI_NOTLARI.md)
- T1–T9 test sonuçları: [`TEST_NOTLARI.md`](TEST_NOTLARI.md)
- Ekran görüntüleri: [`screenshots/`](screenshots/)
