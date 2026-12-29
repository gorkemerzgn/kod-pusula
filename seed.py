"""KodPusula veritabanını şema ve örnek kayıtlarla hazırlar."""

from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "site.db"
SCHEMA_PATH = BASE_DIR / "schema.sql"

ORNEK_KAYITLAR = [
    (
        "Visual Studio Code",
        "Eklenti ekosistemi, entegre terminal ve gelişmiş hata ayıklama özellikleriyle web ve yazılım projeleri için hafif, çok platformlu kod editörü.",
        "Kod Editörü",
    ),
    (
        "GitHub Copilot",
        "Kod yazarken satır içi tamamlama, test önerisi ve sohbet üzerinden kod açıklaması sunan yapay zekâ tabanlı geliştirme yardımcısı.",
        "Kod Asistanı",
    ),
    (
        "Excalidraw – Çizim Tahtası",
        "Mimari şema, akış diyagramı ve hızlı arayüz eskizleri hazırlamak için el çizimi görünümlü çevrim içi beyaz tahta aracı.",
        "Diyagram ve Eskiz",
    ),
    (
        "Figma – Arayüz Tasarımı",
        "Web ve mobil ekran tasarımları, bileşen kütüphaneleri ve etkileşimli prototipler geliştirmek için tarayıcı tabanlı tasarım platformu.",
        "Tasarım",
    ),
    (
        "NotebookLM – Öğrenme Asistanı",
        "Yüklenen ders notları, PDF belgeleri ve makaleler üzerinden kaynaklı özetler ve çalışma soruları üreten yapay zekâ çalışma aracı.",
        "Yapay Zekâ Çalışma Aracı",
    ),
    (
        "Obsidian – İlişkili Notlar",
        "Markdown dosyalarını yerel olarak saklayan, notlar arasında çift yönlü bağlantılar ve bilgi grafiği kuran kişisel bilgi yönetim uygulaması.",
        "Not Alma",
    ),
    (
        "Postman – API Geliştirme",
        "REST API uçlarına istek gönderme, yanıtları inceleme ve koleksiyon tabanlı otomatik doğrulama yapma imkânı sunan test ortamı.",
        "API Testi",
    ),
    (
        "BTK Akademi – Türkçe Eğitim",
        "Programlama, web geliştirme ve yapay zekâ alanlarında ücretsiz Türkçe video dersler ve uygulamalı eğitim içerikleri sunan platform.",
        "Öğrenme Kaynağı",
    ),
]


def seed_database() -> None:
    """Veritabanı klasörünü, tabloyu ve (boşsa) 8 örnek kaydı oluşturur."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    schema_sql = SCHEMA_PATH.read_text(encoding="utf-8")

    conn = sqlite3.connect(DB_PATH)
    try:
        conn.executescript(schema_sql)
        mevcut_sayi = conn.execute("SELECT COUNT(*) FROM icerik").fetchone()[0]
        if mevcut_sayi == 0:
            conn.executemany(
                "INSERT INTO icerik (baslik, aciklama, bilgi) VALUES (?, ?, ?)",
                ORNEK_KAYITLAR,
            )
            conn.commit()
            print(f"{len(ORNEK_KAYITLAR)} örnek kayıt veritabanına eklendi.")
        else:
            print(
                f"Veritabanında zaten {mevcut_sayi} kayıt bulunuyor; tekrar ekleme yapılmadı."
            )
    finally:
        conn.close()


if __name__ == "__main__":
    seed_database()
