# Yapay Zekâ Kullanım Kaydı (AI_NOTLARI.md)

Bu belge, **KodPusula** projesinin geliştirilmesi sürecinde yapay zekâ aracıyla yürütülen tüm ana aşamaları, kullanılan promptların **tam metinlerini**, alınan yanıtların özetlerini, kabul/değişiklik gerekçelerini ve iki özgün kod açıklamasını içerir.

- **Kullanılan Yapay Zekâ Aracı:** Google Antigravity
- **Proje:** KodPusula (BPR201 – İnternet Tabanlı Programlama Final Projesi)

---

## 1. Prompt Kayıtları

### Prompt 1 — Mimari Plan, Proje Bilgileri ve Proje İskeleti

- **Tarih:** 28.12.2026 – 29.12.2026
- **Kullanılan Araç:** Google Antigravity
- **Amaç:** Proje mimari planı ve kabul ölçütlerini çıkarmak, proje bilgilerini netleştirip boş klasör/dosya iskeletini, `.venv` sanal ortamını (`Flask`) ve Git deposunu oluşturmak.

**Promptun Tam Metni (Aşama 1 İskelet Şablonu — 28.12.2026):**
> BPR201 – İnternet Tabanlı Programlama Final Projesi (Yapay Zekâ Destekli Kişisel Web Sitesi) üzerinde sıfırdan çalışacağız. Önce kısa bir mimari plan ve kabul ölçütleri listesi çıkar, ardından boş proje iskeletini oluştur.
>
> Proje bilgileri:
> - Site adı: [SİTE ADI]
> - Konu: [KONU — ör. Türk ve dünya edebiyatından kişisel okuma rehberi]
> - Hedef kitle (1 cümle): [HEDEF KİTLE]
> - Konuya özgü "bilgi" alanı etiketi: [ÖR. Yazar / Kategori / Şehir]
> - GitHub repo adresi: [GITHUB_REPO_URL]
> - Teknoloji: Python 3 + Flask + SQLite + HTML + CSS + Vanilla JS (login yok, dış servis yok).
>
> Oluşturulacak klasör ve dosya yapısı:
> - app.py
> - schema.sql
> - seed.py
> - requirements.txt (Flask içeren)
> - .gitignore (.venv/, __pycache__/, *.pyc, .env, *.zip, *.pdf, data/site.db hariç tutulsun)
> - data/ (içinde .gitkeep)
> - templates/base.html, templates/index.html, templates/icerikler.html, templates/ekle.html, templates/hakkinda.html
> - static/style.css, static/script.js
> - screenshots/ (içinde .gitkeep)
> - README.md, AI_NOTLARI.md, TEST_NOTLARI.md
>
> Kurallar:
> - Bu aşamada sadece iskelet dosyalarını oluştur, henüz tam iş mantığını yazma.
> - Proje içinde `.venv` sanal ortamını oluştur ve `Flask` paketini kur (`requirements.txt` dosyasına yaz).
> - Git deposu yoksa `git init` (ana dal `main`) yap, remote `origin` olarak `[GITHUB_REPO_URL]` adresini ekle.
> - Şartname PDF'i veya geçici dosyaları kesinlikle proje klasörüne kopyalama.
> - Bitince ilk anlamlı commit'i at: `chore: proje plani, klasor yapisi ve iskelet olusturuldu` (henüz pushlama).

**Promptun Tam Metni (5 Proje Bilgisi Netleştirmesi — 29.12.2026):**
> İşte istediğin 5 bilgi:
>
> 1. Site adı: KodPusula
> 2. Konu: Yazılım ve yapay zekâ araçları — kodlama, tasarım ve not alma gibi işlerde kullanılan faydalı araçların kısa kataloğu.
> 3. Hedef kitle: Çalışma hızını artırmak isteyen yazılım öğrencileri ve yeni başlayan geliştiriciler.
> 4. "Bilgi" alanı etiketi: Kullanım Alanı (ör. Kod Asistanı, Not Alma, Tasarım)
> 5. GitHub repo adresi: https://github.com/gorkemerzgn/kod-pusula (henüz pushlama, sadece remote olarak ekle)
>
> Bu bilgilerle önce 1. aşamayı (plan, iskelet, .venv, 1. commit), hemen ardından 2. aşamayı (SQLite şeması, 8 kayıtlık seed.py, Flask API, doğrulama, 2. commit) iki ayrı commit hâlinde sırayla tamamla ve orada dur.
>
> Ufak notlar:
> - Araç isimlerinin çoğu İngilizce olabileceği için seed.py içindeki 8 kayıttan en az 3–4 tanesinin başlığında Türkçe karakter (İ, ı, Ş, Ğ, Ü, Ö, Ç) bulunsun (ör. Excalidraw – Çizim Tahtası, NotebookLM – Öğrenme Asistanı, BTK Akademi – Türkçe Eğitim, Figma – Arayüz Tasarımı gibi) ki sadece başlıkta arama yapan T2 testini rahat yapabilelim.
> - 2. aşama bitince eklediğin 8 başlığı, doğrulama sonuçlarını ve git log --oneline çıktısını kısa olarak yaz; 3. aşamaya geçme, onayımı bekle.

- **Alınan Yanıtın Özeti:** Yapay zekâ ilk prompttaki `[...]` yer tutucularını kendisi doldurmak yerine netleştirme istedi. 5 proje bilgisi paylaşıldıktan sonra mimari plan ve kabul ölçütleri çıkarıldı, 17 iskelet dosyası oluşturuldu, `.venv` kurularak `Flask==3.1.3` yüklendi, `main` dalı ve `origin` remote ile Git deposu başlatıldı ve ilk commit (`chore: proje plani, klasor yapisi ve iskelet olusturuldu`) atıldı.
- **Karar ve Gerekçe:** **Değiştirildi / Netleştirilerek Kabul Edildi.** İlk şablondaki boş yer tutucular gerçek proje bilgileriyle (KodPusula, hedef kitle, Kullanım Alanı, GitHub URL ve Türkçe karakter içeren başlık kuralı) tamamlandı; araç varsayım yapmadan beklediği için yanlış remote veya rastgele konu oluşması engellendi.

---

### Prompt 2 — SQLite Veritabanı Şeması, Seed Verileri ve Flask API

- **Tarih:** 28.12.2026 (29.12.2026'da proje bilgileri netleşince uygulandı)
- **Kullanılan Araç:** Google Antigravity
- **Amaç:** `schema.sql` tablosunu, 8 örnek kayıtlı tekrar güvenli (`idempotent`) `seed.py` betiğini ve SQLite destekli Flask sayfa/API rotalarını (`GET /api/icerikler`, `POST /api/icerikler`) geliştirmek.

**Promptun Tam Metni:**
> Şimdi veritabanı katmanını ve Flask arka yüz API'sini geliştir.
>
> 1. `schema.sql`:
>    Aşağıdaki tabloyu tam olarak oluştur:
>    CREATE TABLE IF NOT EXISTS icerik (
>        id INTEGER PRIMARY KEY AUTOINCREMENT,
>        baslik TEXT NOT NULL,
>        aciklama TEXT NOT NULL,
>        bilgi TEXT,
>        olusturma TEXT DEFAULT CURRENT_TIMESTAMP
>    );
>
> 2. `seed.py`:
>    - `data/` klasörü yoksa oluştursun, `data/site.db` dosyasını `schema.sql` ile hazırlasın.
>    - Konumuza uygun, özgün, kaliteli **8 adet örnek kayıt** eklesin (en az 5 zorunlu; bazılarının başlığında Türkçe `İ, ı, Ş, Ğ, Ü, Ö, Ç` harfleri olsun ki arama testi düzgün yapılabilsin).
>    - `seed.py` iki kez çalıştırılırsa aynı kayıtları tekrar eklemesin (tablo boşsa ekle veya mevcutsa atla).
>
> 3. `app.py`:
>    - SQLite bağlantıları `sqlite3.Row` kullansın ve her zaman `try...finally` ile kapatılsın. Tüm SQL sorguları parametreli (`?`) olsun.
>    - Uygulama açılırken `data/` ve `icerik` tablosu yoksa otomatik oluştursun.
>    - Sayfa rotaları (şimdilik ilgili HTML şablonunu döndürsün):
>      - `GET /` (Ana Sayfa — veritabanındaki toplam içerik sayısını şablona dinamik olarak geçirsin)
>      - `GET /icerikler`
>      - `GET /ekle`
>      - `GET /hakkinda`
>    - API uçları:
>      - `GET /api/icerikler`: tüm kayıtları `id DESC` sıralı (yeni eklenen en üstte) JSON dizisi olarak döndürsün (`200`).
>      - `POST /api/icerikler`: `request.get_json(silent=True)` ile JSON okusun; `baslik`, `aciklama`, `bilgi` alanlarını `strip()` etsin. JSON bozuksa veya `baslik` eksik/boşsa `400` durum koduyla `{"hata": "Başlık alanı zorunludur."}` döndürsün. `aciklama` boş bırakılırsa `NOT NULL` hatası vermemesi için `""` olarak kaydetsin. Başarılı kayıtta `201` ile eklenen kaydı JSON döndürsün.
>
> 4. Doğrulama:
>    - `seed.py` çalıştırıp 8 kaydın eklendiğini doğrula.
>    - Flask test client veya `curl` ile `GET /api/icerikler` (200), boş başlıkla `POST /api/icerikler` (400) ve geçerli `POST` (201) testlerini yap; deneme için eklediğin kaydı sil ki veritabanında temiz 8 kayıt kalsın.
>    - 2. anlamlı commit'i at: `feat: SQLite semasi, seed verileri ve Flask API uclari eklendi`.

- **Alınan Yanıtın Özeti:** `schema.sql` birebir oluşturuldu; `seed.py` içine Türkçe harf ailelerini (`Ç, ğ, ı, İ, Ö, ş, ü`) kapsayan 8 özgün yazılım/yapay zekâ aracı ve tablo boş değilse eklemeyi atlayan kontrol yazıldı. `app.py` içinde `sqlite3.Row`, `try...finally`, parametreli `?` sorguları, `app.json.ensure_ascii = False`, otomatik `init_db()` ve tüm sayfa/API uçları geliştirildi. `seed.py` iki kez çalıştırılarak ve Flask test client ile `200`/`400`/`201` uçları doğrulanarak 2. commit (`feat: SQLite semasi, seed verileri ve Flask API uclari eklendi`) atıldı.
- **Karar ve Gerekçe:** **Kabul Edildi.** Veritabanı bağlantıları güvenli kapatıldığı, parametreli sorgularla SQL enjeksiyonu önlendiği, boş başlık `400` ile reddedildiği ve 8 kayıt T2 Türkçe karakter testine tam uygun hazırlandığı için kod kabul edildi.

---

### Prompt 3 — HTML Şablonları ve İstemci Tarafı JavaScript (`static/script.js`)

- **Tarih:** 29.12.2026
- **Kullanılan Araç:** Google Antigravity
- **Amaç:** Sabit kart gömmeden 5 Jinja2 şablonunu ve tek seferlik API çekimi, yalnızca başlıkta Türkçe uyumlu canlı filtreleme ve Ekle form gönderimini yürüten `static/script.js` dosyasını yazmak.

**Promptun Tam Metni:**
> 3. aşamaya geçelim. Şimdi tüm HTML şablonlarını ve `static/script.js` dosyasını yaz. İçeriklerin hiçbiri HTML içine sabit gömülmesin; API'den okunup yazılsın.
>
> Kararlarımız:
> - Mevcut 8 araç başlığı aynen kalsın (`seed.py` ve `data/site.db` değişmesin).
> - `Hakkında` sayfasında odak konuyu seçme gerekçesi ve ziyaretçiye faydası olsun; en altta 1 satır kısa not olarak "Görkem Erözgün – Bartın Üniversitesi Bilgisayar Programcılığı (BPR201)" bilgisi yer alsın.
> - `Ekle` sayfasında kayıt başarılı olunca başka sayfaya yönlendirme; formun hemen altında "Son Eklenen İçerik" önizleme kartı görünsün ki ekran görüntüsünde form ve yeni kart aynı karede yer alabilsin.
>
> Yapılacaklar:
> 1. `templates/base.html`:
>    - `lang="tr"`, responsive viewport meta etiketi, ortak `static/style.css` ve `static/script.js` (`defer` veya `</body>` öncesi) bağlantıları.
>    - Her sayfada birebir aynı ortak menü: **Ana Sayfa** (`/`), **İçerikler** (`/icerikler`), **Ekle** (`/ekle`), **Hakkında** (`/hakkinda`). Aktif sayfa `aria-current="page"` ile işaretlensin.
>    - Temiz bir `<main>` ve kısa bir `<footer>`.
>
> 2. `templates/index.html` (Ana Sayfa):
>    - Site adı (`KodPusula`), 1 cümlelik hedef kitle, kısa tanıtım metni, `app.py`'nin şablona gönderdiği dinamik toplam içerik sayısı ve İçerikler sayfasına belirgin bir bağlantı düğmesi.
>
> 3. `templates/icerikler.html` (İçerikler):
>    - `<label for="arama-kutusu">` ile erişilebilir arama kutusu (`id="arama-kutusu"`), **Temizle** düğmesi, **sonuç sayacı** (`aria-live="polite"`), **boş sonuç mesajı** (başta gizli) ve kart listesi konteyneri.
>    - Her kartta başlık, açıklama ve **Kullanım Alanı** etiketiyle `bilgi` alanı gösterilsin.
>
> 4. `templates/ekle.html` (Ekle):
>    - `novalidate` özelliğine sahip form (kendi erişilebilir hata mesajımızı göstermek için).
>    - Her biri `<label>` ile bağlı `baslik` (zorunlu), `aciklama` (`textarea`) ve `bilgi` (`Kullanım Alanı`) alanları + **Kaydet** düğmesi.
>    - Hata/başarı mesaj alanı (`aria-live="polite"`).
>    - Formun hemen altında, kayıt başarılı olduğunda dolacak **"Son Eklenen İçerik"** önizleme alanı (başta gizli) ve İçerikler sayfasına gitme bağlantısı.
>
> 5. `templates/hakkinda.html` (Hakkında):
>    - Konuyu seçme gerekçesi, sitenin ziyaretçiye nasıl yardımcı olduğu, kullanılan teknolojilerin kısa özeti ve en altta 1 satırlık öğrenci/ders notu.
>
> 6. `static/script.js`:
>    - **İçerikler sayfası:** Sayfa açılırken `GET /api/icerikler` **yalnızca bir kez** çağrılsın, veriler bellekte bir dizide tutulsun. `input` event listener ile yazdıkça **yalnızca kart başlıkları (`baslik`)** tarayıcıda filtrelensin (açıklama/bilgi alanına bakmasın). Arama `trim()` ve `toLocaleLowerCase('tr-TR')` ile büyük/küçük harf ve baş/son boşluk duyarsız olsun. Sadece boşluk yazılırsa tüm kartlar görünsün. Sonuç sayacı anlık güncellensin; eşleşme 0 ise boş sonuç mesajı görünsün. **Temizle** düğmesi kutuyu boşaltsın, tüm kartları göstersin ve odağı kutuya versin.
>    - **Ekle sayfası:** `submit` event listener ile `fetch('/api/icerikler', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: ... })` gönderilsin. Başlık boşsa (veya API `400` dönerse) kayıt oluşmasın ve net hata mesajı görünsün. Başarılı olursa (`201`) başarı mesajı görünsün, form temizlensin ve dönen yeni kayıt formun altındaki "Son Eklenen İçerik" önizleme kartına basılsın.
>    - XSS riski olmaması için kartları `innerHTML` yerine `document.createElement` ve `textContent` ile oluştur.
>    - Her iki sayfada da ortak script yüklendiği için elemanların varlığını kontrol et (`if (aramaKutusu) ...`), diğer sayfalarda konsol hatası oluşmasın.
>
> Kurallar:
> - `static/style.css` dosyasını bu aşamada yazma (4. aşamada yapacağız).
> - `app.py` içindeki çalışan API ve rotaları bozma (sadece şablona gönderilen değişken adını eşleştir).
> - Bitince 3. anlamlı commit'i at: `feat: 4 sayfa, ekle formu ve canli baslik arama filtresi eklendi` (henüz pushlama).
> - Değiştirdiğin dosyaların kısa listesini, 4 sayfanın `200` döndüğüne dair hızlı kontrolü ve `git log --oneline` çıktısını paylaş; 4. aşamaya geçme, onayımı bekle.

- **Alınan Yanıtın Özeti:** `base.html`, `index.html`, `icerikler.html`, `ekle.html`, `hakkinda.html` ve `static/script.js` oluşturuldu. Kartlar `innerHTML` yerine `document.createElement` ve `textContent` ile üretildi; sayfa içi eleman varlık kontrolleriyle diğer sayfalarda konsol hatası engellendi. 4 sayfanın `200` döndüğü, HTML içinde sabit kart bulunmadığı ve `node --check static/script.js` sözdiziminin temiz olduğu doğrulanıp 3. commit (`feat: 4 sayfa, ekle formu ve canli baslik arama filtresi eklendi`) atıldı.
- **Karar ve Gerekçe:** **Kabul Edildi.** Tüm erişilebilirlik etiketleri (`<label>`, `aria-current="page"`, `aria-live="polite"`), XSS koruması ve yalnızca başlığa bakan Türkçe normalizasyon gereksinimleri eksiksiz sağlandığı için kabul edildi.

---

### Prompt 4 — Ortak CSS, 390 px Mobil Düzen ve Klavye Erişilebilirliği

- **Tarih:** 29.12.2026
- **Kullanılan Araç:** Google Antigravity
- **Amaç:** Açık tema ve lacivert+mavi renk paletiyle `static/style.css` dosyasını hazırlamak, `390 px` mobil genişlikte sıfır yatay taşma ve yüksek görünürlüklü `:focus-visible` klavye odağı sağlamak.

**Promptun Tam Metni:**
> 4. aşamaya geçelim. Şimdi `static/style.css` dosyasını yazarak KodPusula için sade, modern ve okunaklı bir tasarım yap. (Gerekirse sadece ufak class eklemeleri için HTML şablonlarına dokunabilirsin; mevcut `id`'leri, `script.js` mantığını, `app.py`'yi ve veritabanını kesinlikle bozma.)
>
> Tasarım tercihlerimiz:
> - **Tema:** Açık tema (temiz kırık beyaz/açık gri sayfa zemini, beyaz kartlar, koyu okunaklı metin).
> - **Renk havası:** Sade ve profesyonel **lacivert + mavi** tonları (CSS değişkenleriyle tanımla; başlık/menü ve ana vurgularda koyu lacivert, butonlar/linkler/odak çerçevesinde canlı ama göz yormayan mavi).
> - **Tipografi:** Harici CDN veya font linki kullanma; sistem fontlarıyla (ör. Segoe UI / system-ui) çevrimdışı da şık ve net görünsün.
>
> Sayfa ve bileşen gereksinimleri:
> - `*, *::before, *::after { box-sizing: border-box; }` ile taşma koruması ekle.
> - `[hidden] { display: none !important; }` kuralını mutlaka ekle ki `#bos-sonuc` veya `#son-eklenen-bolumu` gibi gizli alanlar flex/grid yüzünden yanlışlıkla görünmesin.
> - **Ortak başlık ve menü (`base.html`):** Site adı ve 4 menü bağlantısı (`Ana Sayfa · İçerikler · Ekle · Hakkında`) düzenli dursun; aktif sayfa (`[aria-current="page"]`) görsel olarak net seçilsin.
> - **Ana Sayfa (`index.html`):** Dengeli tanıtım (hero) alanı, hedef kitle cümlesi, dinamik toplam içerik sayısını öne çıkaran sade bir sayaç/kart ve "İçerikler" sayfasına belirgin bir buton.
> - **İçerikler (`icerikler.html`):** Düzenli arama çubuğu (`#arama-kutusu` + `#temizle-btn`), belirgin sonuç sayacı, dikkat çeken ama sade boş sonuç kutusu ve temiz ızgara (grid) kart düzeni. Her kartta başlık, açıklama ve "Kullanım Alanı" için şık bir etiket/rozet (badge) olsun.
> - **Ekle (`ekle.html`):** Rahat okunan form alanları, belirgin Kaydet butonu, net hata (kırmızı ton) ve başarı (yeşil ton) mesaj stilleri. Form ve altındaki **"Son Eklenen İçerik"** önizleme kartı ekran görüntüsünde aynı kareye rahatça sığacak kadar dengeli ve kompakt olsun.
> - **Hakkında (`hakkinda.html`):** Okumayı kolaylaştıran maksimum metin genişliği, düzenli teknoloji özeti ve en altta sade öğrenci/ders notu.
> - **390 px mobil görünüm (kritik):** `@media` kurallarıyla **390 px genişlikte hiçbir sayfada yatay taşma olmasın** (`scrollWidth <= innerWidth`). Menü bağlantıları taşmadan sarılsın/yerleşsin, arama kutusu ve Temizle düğmesi düzgün hizalansın, kartlar tek sütuna düşsün, uzun kelimeler `overflow-wrap: anywhere` ile kırılsın.
> - **Klavye erişilebilirliği (kritik):** Tüm link, input, textarea ve butonlarda net **görünür odak (`:focus-visible`)** stili olsun; `Tab` ile gezinirken kullanıcının nerede olduğu açıkça belli olsun. Metin kontrastları yüksek olsun.
>
> Kurallar:
> - `static/script.js` içindeki mevcut hata/başarı mesaj class'larını veya gizleme yöntemini (`hidden` / class) önceden okuyup CSS seçicilerini birebir onlarla eşleştir.
> - `app.py`, `seed.py` ve `data/site.db` değişmesin.
> - Bitince 4. anlamlı commit'i at: `style: ortak CSS, 390px mobil duzen ve klavye erisilebilirligi eklendi` (henüz pushlama).
> - Değiştirdiğin dosyaların kısa listesini, 4 sayfanın hâlâ `200` döndüğünü (ve mümkünse 390 px yatay taşma kontrolünü) ve `git log --oneline` çıktısını paylaş; 5. aşamaya geçme, onayımı bekle.

- **Alınan Yanıtın Özeti:** Şablonlardaki ve `script.js`'deki tüm sınıflar okunduktan sonra HTML dosyalarına hiç dokunmadan yalnızca `static/style.css` yazıldı. CSS değişkenleriyle açık tema + lacivert/mavi palet, `[hidden] { display: none !important; }`, koyu üst menüde açık mavi `:focus-visible`, rozetli kart ızgarası, kompakt form+önizleme düzeni ve `@media (max-width: 640px)` mobil kuralları eklendi. Headless Chrome ile `390×844` genişlikte 4 sayfada da `scrollWidth = 390` (0 taşma) doğrulanıp 4. commit (`style: ortak CSS, 390px mobil duzen ve klavye erisilebilirligi eklendi`) atıldı.
- **Karar ve Gerekçe:** **Kabul Edildi.** Mevcut HTML/JS yapısını değiştirmeden tüm görsel, kontrast, erişilebilirlik ve `390 px` mobil gereksinimler karşılandığı ve gerçek tarayıcı ölçümü geçtiği için kabul edildi.

---

### Prompt 5 — T1–T9 Doğrulama, Ekran Görüntüleri, Hata Ayıklama, Dokümantasyon ve GitHub Push

- **Tarih:** 29.12.2026
- **Kullanılan Araç:** Google Antigravity
- **Amaç:** T1–T9 testlerinin tamamını gerçek tarayıcıda çalıştırmak, 5 zorunlu ekran görüntüsünü almak, çıkan sorunları gidermek, `README.md` / `AI_NOTLARI.md` / `TEST_NOTLARI.md` belgelerini hazırlamak ve 5. commit ile GitHub'a göndermek.

**Promptun Tam Metni:**
> 5. aşamaya geçelim. Bu adımda T1–T9 testlerinin tamamını gerçek çalıştıracak, 5 zorunlu ekran görüntüsünü alacaksın, 3 Markdown dokümanını hazırlayıp 5. commit'le birlikte GitHub'a pushlayacaksın. (ZIP ve PDF dosyasını bu adımda OLUŞTURMA; onları son adımda ayrı yaptıracağım.)
>
> 1. T1–T9 Testleri ve 5 Ekran Görüntüsü (4. aşamada kullandığın Headless Chrome yöntemiyle):
>    - Flask sunucusunu (`app.py`) başlat. Önce `data/site.db` içinde temiz 8 kayıt olduğunu doğrula.
>    - Tüm ekran görüntülerini `screenshots/` klasörüne kaydet (API yanıtının ve kartların ekrana tam yüklenmesini bekle; geçici test/ekran görüntüsü scriptlerini proje klasörüne değil `$env:TEMP` içine yaz ve bitince sil):
>      - `01_ana_sayfa.png`: `/` (Ana Sayfa, masaüstü genişlik ör. 1280×800, dinamik 8 sayısı net görünsün).
>      - `02_normal_arama.png`: `/icerikler` sayfasında bir başlığın ayırt edici bölümünü yaz (ör. `not` veya `asistan` — sadece başlıklarda arandığı da net olsun), eşleşen kartlar ve güncel sayaç görünsün (**T1**).
>      - **T2** kontrolü: Harf büyüklüğünü değiştirip başa/sona boşluk ekle (ör. `  çİzİm  ` veya `  ÖĞRENME  `), aynı başlığın eşleştiğini doğrula.
>      - `03_bos_sonuc.png`: Hiçbir başlıkta olmayan bir ifade yaz (ör. `xyz123yok`), sayacın `0` olduğunu ve boş sonuç mesajının göründüğünü doğrula (**T3**).
>      - **T4** kontrolü: `Temizle` düğmesine bas (tüm 8 kart gelsin), ardından yalnızca boşluk (`   `) yaz (yine tüm 8 kart gelsin).
>      - **T5** kontrolü: Her sayfadaki ortak menü bağlantılarının (`Ana Sayfa`, `İçerikler`, `Ekle`, `Hakkında`) doğru sayfalara gittiğini doğrula.
>      - `05_mobil_390px.png`: Ekranı **390×844** genişliğe getir (`/icerikler` sayfası), yatay taşma olmadığını (`scrollWidth <= innerWidth`) ve `Tab` tuşuyla arama kutusu ile düğmeye klavyeyle ulaşıldığını doğrula (**T6**).
>      - **T7** kontrolü ve `04_ekle_ve_yeni_kart.png`: `/ekle` sayfasından gerçekçi bir yeni kart ekle (ör. Başlık: `Insomnia – API İstemcisi`, Kullanım Alanı: `API Testi`, Açıklama: `REST isteklerini düzenlemek için hafif istemci.`). Kayıt başarılı olduktan sonra hem **Ekle formunun** hem de alttaki **Son Eklenen İçerik** önizleme kartının aynı karede net göründüğü `04_ekle_ve_yeni_kart.png` görselini al (gerekirse tam sayfa veya 1280×1050 yükseklik kullan). Ardından sayfayı yenile / `/icerikler` sayfasına gidip yeni kartın kalıcı olarak göründüğünü (9 kayıt) doğrula.
>      - **T8** kontrolü: Flask sunucusunu durdurup yeniden başlat; önceki 9 kaydın SQLite'tan eksiksiz geri geldiğini doğrula.
>      - **T9** kontrolü: `/ekle` sayfasında başlığı boş bırakıp gönder; kayıt oluşmadığını (hâlâ 9 kayıt) ve hata mesajının göründüğünü doğrula.
>    - Testlerde bir hata/bozukluk çıkarsa (ör. Türkçe karakter eşleşmesi, sayaç, taşma, gizli alan) önce onu düzelt, sonra tekrar doğrula.
>    - Testler bitince T7'de eklediğin geçici deneme kaydını (`Insomnia – API İstemcisi`) sil ki `data/site.db` yine temiz 8 kayıtla kalsın.
>
> 2. `README.md`:
>    - Site adı (`KodPusula`), amaç, hedef kitle (1 cümle), kullanılan teknolojiler.
>    - `data/site.db` dosyasının repoda tutulmadığı, `seed.py` ile sıfırdan üretildiği açıkça yazılsın.
>    - Sıfırdan kurulum ve çalıştırma adımları (`.venv` oluşturma/etkinleştirme, `pip install -r requirements.txt`, `python seed.py`, `python app.py`).
>    - Veritabanı şeması (`icerik` tablosu) ve API uçları (`GET /api/icerikler`, `POST /api/icerikler`).
>    - GitHub depo bağlantısı: `https://github.com/gorkemerzgn/kod-pusula`
>
> 3. `AI_NOTLARI.md`:
>    - Bu sohbette verdiğim 5 ana promptun **tam metnini** (kesinlikle özetlemeden!) sırayla yaz (1. aşama + 5 bilgi cevabım, 2. aşama, 3. aşama, 4. aşama, 5. aşama). Her biri için:
>      - Tarih (gerçek günlere uygun: 28.12.2026 / 29.12.2026)
>      - Kullanılan Araç (`Google Antigravity`)
>      - Amaç
>      - Promptun Tam Metni
>      - Alınan Yanıtın Özeti
>      - Karar (Kabul / Değiştirildi) ve Kısa Gerekçe
>    - En alta **2 kod açıklaması** ekle — her biri için dosya adı (`static/script.js`), satır aralığı, ilgili kod parçası ve sanki öğrenci kendi cümleleriyle sözlüde anlatıyormuş gibi sade, akıcı bir açıklama olsun:
>      (1) Bir `addEventListener` (`input` veya `submit`) ne yapıyor?
>      (2) Arama filtreleme koşulu (`filter` + `trim` + `toLocaleLowerCase`) nasıl çalışıyor?
>
> 4. `TEST_NOTLARI.md`:
>    - T1–T9 için şu sütunlarla tablo oluştur: `No | Test Girdisi | Beklenen Sonuç | Gerçekleşen Sonuç | Karar | Ekran Görüntüsü`.
>    - Tüm satırları az önce gerçekten aldığın sonuçlarla doldur; ilgili satırlara `screenshots/02_normal_arama.png` vb. dosya adlarını yaz. (T8'de sunucu kapat-aç işlemini, T7'de test kaydının sonradan temizlendiğini kısaca not düş.)
>
> 5. Güvenlik, Commit, Push ve Kapanış:
>    - Repoda `.env`, şifre veya API anahtarı olmadığını doğrula.
>    - `data/site.db`, `.venv`, `__pycache__`, geçici dosyalar, ZIP/PDF veya şartname PDF'inin stage edilmediğinden emin ol.
>    - 5. anlamlı commit'i at: `docs: T1-T9 testleri, ekran goruntuleri ve dokumanlar eklendi`
>    - `git push -u origin main` çalıştırarak GitHub'a gönder.
>    - Arka plandaki Flask sunucusunu kapat (5000 portu boşalsın) ve `$env:TEMP` içindeki geçici scriptleri temizle.
>    - Sonuçta bana: (a) T1–T9 kısa sonuç tablosu, (b) `screenshots/` içindeki 5 dosyanın adı ve boyutu, (c) `git log --format="%h | %ad | %s" --date=short` çıktısı, (d) push sonucu ve `git status --short` çıktısını paylaş.

- **Alınan Yanıtın Özeti:** Headless Chrome + gerçek Flask sunucusuyla T1–T9 testleri çalıştırıldı ve 5 ekran görüntüsü alındı. İlk denemede test otomasyon betiğindeki `stderr=subprocess.PIPE` tamponu dolduğu için T7 aşamasında Flask alt süreci kilitlendi (hata ayıklama); `stderr=subprocess.DEVNULL` ve parçalı WebSocket çerçeve desteği eklenerek sorun giderildi ve tüm T1–T9 testleri tek seferde geçti. 5 ekran görüntüsü görsel olarak incelendi, T7 deneme kaydı ile geçici betikler temizlendi, 3 doküman hazırlanıp 5. commit ile GitHub'a gönderildi.
- **Karar ve Gerekçe:** **Değiştirildi / Hata Ayıklanarak Kabul Edildi.** Test otomasyonundaki alt süreç tampon hatası giderildikten sonra T1–T9 sonuçlarının ve ekran görüntülerinin tamamı doğrulandığı için kabul edildi.

---

### Prompt 6 — Ana Sayfa Tasarımının Modernleştirilmesi

- **Tarih:** 29.12.2026
- **Kullanılan Araç:** Google Antigravity
- **Amaç:** Diğer 3 sayfaya, JavaScript mantığına, arka yüze ve veritabanına dokunmadan yalnızca Ana Sayfayı (`templates/index.html`) iki sütunlu modern hero, koyu lacivert dinamik sayaç kartı ve 3 özellik kartı düzenine taşımak; ardından `screenshots/01_ana_sayfa.png` ekran görüntüsünü yenilemek.

**Promptun Tam Metni:**
> Sadece Ana Sayfa (`templates/index.html`) tasarımını modernleştir ve daha dengeli hâle getir. Diğer sayfalara (`base.html`, `icerikler.html`, `ekle.html`, `hakkinda.html`), `static/script.js`, `app.py`, `seed.py` ve `data/site.db` dosyalarına KESİNLİKLE dokunma.
>
> Yeni CSS kurallarını yalnızca `home-` önekli sınıflara yazıp `static/style.css` dosyasının sonuna ekle ki diğer 3 sayfanın görünümü tek piksel bile değişmesin.
>
> İstediğim yeni Ana Sayfa düzeni:
> 1. **Dış kapsayıcı:** Mevcut büyük tek beyaz kutuyu ve üstündeki kalın lacivert çizgiyi kaldır; genişliği rahat kullanan temiz, açık bir iki sütunlu hero ızgarası (`grid`, ör. `1.35fr 0.85fr`) yap.
> 2. **Sol sütun (tanıtım ve aksiyonlar):**
>    - Üstte küçük ve şık bir etiket: `YAZILIM VE YAPAY ZEKÂ ARAÇLARI KATALOĞU`
>    - Daha büyük, güçlü bir `KodPusula` ana başlığı
>    - Altında kısa tanıtım paragrafı (ferah satır aralığıyla)
>    - Hedef kitle cümlesini gri büyük kutu yerine solda ince mavi çizgili sade bir vurgu satırı olarak göster
>    - En altta yan yana `İçerikleri İncele →` (dolu mavi ana buton) ve `Yeni Araç Ekle` (ince çerçeveli ikincil buton)
> 3. **Sağ sütun (öne çıkan dinamik sayaç kartı):**
>    - Üst menüyle uyumlu koyu lacivert şık bir vurgu kartı oluştur (arka planda harici görsel/CDN kullanmadan saf CSS ile çok hafif geometrik ızgara veya ışık efekti olabilir).
>    - İçinde sade bir inline SVG pusula/kod ikonu, kocaman ve net **`{{ toplam_icerik }}`** sayısı, altında `"Kayıtlı Araç"` başlığı ve küçük alt bilgi olarak `"SQLite veritabanından dinamik olarak yüklenir"` yazsın.
> 4. **Alt satır (3 eşit özellik kartı):**
>    - Hero bölümünün altında yan yana 3 sade, beyaz, ince çerçeveli küçük özellik kartı olsun (diğer içeriklerden kopya araç ismi/veri gömme; sadece sitenin özelliklerini anlat):
>      - **Anlık Başlık Arama:** Türkçe harf ve boşluk duyarsız canlı filtreleme
>      - **Kalıcı SQLite Kaydı:** Yeni eklenen araçlar sunucu yeniden başlasa da korunur
>      - **Sade REST API:** `GET` ve `POST` uçlarıyla dinamik veri akışı
>
> Kurallar ve doğrulama:
> - Tüm zorunlu ögeler (`KodPusula`, 1 cümle hedef kitle, kısa tanıtım, dinamik `{{ toplam_icerik }}`, İçerikler linki) eksiksiz kalsın.
> - `390×844` mobil genişlikte her şey tek sütuna sorunsuz düşsün ve `scrollWidth <= innerWidth` olsun; diğer 3 sayfanın da bozulmadığını doğrula.
> - `:focus-visible` klavye odak stilleri belirgin kalsın.
> - Flask sunucusunu yeniden başlat (gerekirse) ve `http://127.0.0.1:5000` adresini çalışır bırak; şimdilik **commit, push veya ekran görüntüsü güncellemesi yapma**, önce tarayıcıda yenileyip ben bakacağım.

- **Alınan Yanıtın Özeti:** Yalnızca `templates/index.html` güncellendi ve `static/style.css` sonuna `home-` önekli sınıflar eklendi; diğer sayfalara, `static/script.js`, `app.py`, `seed.py` ve `data/site.db` dosyalarına dokunulmadı. Masaüstü (`1280×800`) 2 sütun hero + 3 özellik kartı düzeni ile `390×844` mobil genişlikte 4 sayfanın tamamında tek sütun akış ve `0` yatay taşma doğrulandı. Canlı tarayıcı incelemesinin ardından eski `screenshots/01_ana_sayfa.png` silinerek `1280×900` çözünürlükte yeni Ana Sayfa ekran görüntüsü oluşturuldu.
- **Karar ve Gerekçe:** **Kabul.** Önceki tek sütunlu hero kartının masaüstü genişlikte sağ tarafta boşluk bırakması nedeniyle daha dengeli iki sütunlu vitrine geçildi; izole `home-` sınıflarıyla diğer 3 sayfa korunduğu, `390×844` mobil erişilebilirlik korunduğu ve ardından `01_ana_sayfa.png` görseli `1280×900` olarak yenilendiği için kabul edildi.

---

## 2. Kod Açıklamaları (Kendi Sözlerimle)

### Açıklama 1 — Olay Dinleyicisi (`addEventListener`) Ne Yapıyor?

- **Dosya:** `static/script.js`
- **Satırlar:** `103–111`

```javascript
aramaKutusu.addEventListener("input", icerikleriFiltrele);

if (temizleBtn) {
    temizleBtn.addEventListener("click", () => {
        aramaKutusu.value = "";
        icerikleriFiltrele();
        aramaKutusu.focus();
    });
}
```

**Kendi Sözlerimle Açıklama:**
Buradaki ilk `addEventListener`, İçerikler sayfasındaki arama kutusunu `"input"` olayı üzerinden sürekli dinliyor. Yani kullanıcı arama kutusuna her harf yazdığında, harf sildiğinde ya da bir metin yapıştırdığında sayfayı yenilemeden ve sunucuya yeniden istek atmadan doğrudan `icerikleriFiltrele` fonksiyonu çağrılıyor. Böylece ekrandaki kartlar ve sonuç sayacı anlık olarak güncelleniyor. Hemen altındaki `"click"` dinleyicisi ise **Temizle** düğmesine bağlanmış durumda; düğmeye basıldığında kutudaki metni sıfırlıyor, ardından `icerikleriFiltrele()` fonksiyonunu tekrar çalıştırarak veritabanından daha önce çekilmiş tüm kartları ekrana geri getiriyor ve `aramaKutusu.focus()` ile imleci yeniden arama kutusuna taşıyarak klavye kullanımını kolaylaştırıyor.

---

### Açıklama 2 — Arama Filtreleme Koşulu Nasıl Çalışıyor?

- **Dosya:** `static/script.js`
- **Satırlar:** `7–9` ve `89–101`

```javascript
function normalizeMetin(metin) {
    return String(metin || "").trim().toLocaleLowerCase("tr-TR");
}
```

```javascript
function icerikleriFiltrele() {
    const aranan = normalizeMetin(aramaKutusu.value);

    if (aranan === "") {
        kartlariGoster(tumIcerikler);
        return;
    }

    const eslesenler = tumIcerikler.filter((kayit) =>
        normalizeMetin(kayit.baslik).includes(aranan)
    );
    kartlariGoster(eslesenler);
}
```

**Kendi Sözlerimle Açıklama:**
Arama yapılırken önce kullanıcının kutuya yazdığı metin `normalizeMetin` fonksiyonundan geçiyor. Bu fonksiyon `trim()` ile baştaki ve sondaki gereksiz boşlukları temizliyor, `toLocaleLowerCase("tr-TR")` ile de metni Türkçe harf kurallarına uygun şekilde küçük harfe çeviriyor (örneğin büyük `İ` harfi küçük `i`, büyük `Ö` harfi küçük `ö` oluyor). Eğer temizlenen metin tamamen boşsa — yani kutu boş bırakılmışsa ya da yalnızca boşluk karakteri yazılmışsa — `if (aranan === "")` koşulu devreye giriyor ve filtreleme yapmadan bellekteki `tumIcerikler` listesinin tamamı ekrana basılıyor. Kullanıcı anlamlı bir ifade yazdıysa `tumIcerikler.filter(...)` dizideki her kaydı tek tek dolaşıyor ve **sadece `kayit.baslik`** alanını aynı normalizasyondan geçirip `.includes(aranan)` ile kontrol ediyor. Açıklama ya da kullanım alanı alanına bakılmadığı için yalnızca başlığında aranan kelime parçası geçen kartlar yeni listeye alınıp ekranda gösteriliyor; eşleşen kart yoksa boş sonuç mesajı açılıyor.
