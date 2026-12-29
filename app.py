"""KodPusula - Flask web uygulaması ve SQLite REST API."""

from pathlib import Path
import sqlite3
from flask import Flask, jsonify, render_template, request

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "site.db"
SCHEMA_PATH = BASE_DIR / "schema.sql"

app = Flask(__name__)
app.json.ensure_ascii = False


def get_db_connection() -> sqlite3.Connection:
    """SQLite veritabanına sqlite3.Row destekli bağlantı açar."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """data/ klasörünü ve icerik tablosunu yoksa otomatik oluşturur."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    schema_sql = SCHEMA_PATH.read_text(encoding="utf-8")
    conn = get_db_connection()
    try:
        conn.executescript(schema_sql)
        conn.commit()
    finally:
        conn.close()


def _clean_text(value: object) -> str:
    """Metin değerini temizler; metin değilse boş string döndürür."""
    if isinstance(value, str):
        return value.strip()
    return ""


init_db()


@app.route("/")
def index():
    """Ana Sayfa - veritabanındaki toplam içerik sayısını dinamik gösterir."""
    conn = get_db_connection()
    try:
        row = conn.execute("SELECT COUNT(*) AS toplam FROM icerik").fetchone()
        toplam_icerik = row["toplam"] if row is not None else 0
    finally:
        conn.close()
    return render_template("index.html", toplam_icerik=toplam_icerik)


@app.route("/icerikler")
def icerikler():
    """İçerikler sayfası."""
    return render_template("icerikler.html")


@app.route("/ekle")
def ekle():
    """Yeni içerik ekleme sayfası."""
    return render_template("ekle.html")


@app.route("/hakkinda")
def hakkinda():
    """Hakkında sayfası."""
    return render_template("hakkinda.html")


@app.route("/api/icerikler", methods=["GET"])
def api_icerikleri_listele():
    """Tüm içerik kayıtlarını id DESC sıralı JSON dizisi olarak döndürür."""
    conn = get_db_connection()
    try:
        rows = conn.execute(
            "SELECT id, baslik, aciklama, bilgi, olusturma "
            "FROM icerik ORDER BY id DESC"
        ).fetchall()
        kayitlar = [dict(row) for row in rows]
    finally:
        conn.close()
    return jsonify(kayitlar), 200


@app.route("/api/icerikler", methods=["POST"])
def api_icerik_ekle():
    """Yeni içerik kaydı oluşturur; başlık eksik veya boşsa 400 döndürür."""
    veri = request.get_json(silent=True)
    if not isinstance(veri, dict):
        return jsonify({"hata": "Başlık alanı zorunludur."}), 400

    baslik = _clean_text(veri.get("baslik"))
    if not baslik:
        return jsonify({"hata": "Başlık alanı zorunludur."}), 400

    aciklama = _clean_text(veri.get("aciklama"))
    bilgi = _clean_text(veri.get("bilgi"))

    conn = get_db_connection()
    try:
        cursor = conn.execute(
            "INSERT INTO icerik (baslik, aciklama, bilgi) VALUES (?, ?, ?)",
            (baslik, aciklama, bilgi),
        )
        yeni_id = cursor.lastrowid
        conn.commit()
        yeni_kayit = conn.execute(
            "SELECT id, baslik, aciklama, bilgi, olusturma "
            "FROM icerik WHERE id = ?",
            (yeni_id,),
        ).fetchone()
    finally:
        conn.close()

    return jsonify(dict(yeni_kayit)), 201


if __name__ == "__main__":
    app.run(debug=True)
