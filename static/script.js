"use strict";

/**
 * Arama karşılaştırmaları için metni baş/son boşluklardan arındırır
 * ve Türkçe yerel kurallarına göre küçük harfe dönüştürür.
 */
function normalizeMetin(metin) {
    return String(metin || "").trim().toLocaleLowerCase("tr-TR");
}

/**
 * Verilen içerik kaydı için güvenli (XSS korumalı) bir kart öğesi oluşturur.
 */
function kartOlustur(kayit) {
    const kart = document.createElement("article");
    kart.className = "card";

    const baslik = document.createElement("h2");
    baslik.className = "card-title";
    baslik.textContent = kayit.baslik || "";

    const aciklama = document.createElement("p");
    aciklama.className = "card-description";
    aciklama.textContent = kayit.aciklama || "Açıklama eklenmemiş.";

    const bilgiSatiri = document.createElement("p");
    bilgiSatiri.className = "card-meta";

    const bilgiEtiketi = document.createElement("span");
    bilgiEtiketi.className = "meta-label";
    bilgiEtiketi.textContent = "Kullanım Alanı: ";

    const bilgiDegeri = document.createElement("span");
    bilgiDegeri.className = "meta-value";
    bilgiDegeri.textContent = kayit.bilgi || "Belirtilmedi";

    bilgiSatiri.append(bilgiEtiketi, bilgiDegeri);
    kart.append(baslik, aciklama, bilgiSatiri);

    return kart;
}

/**
 * İçerikler sayfasını başlatır: verileri API'den bir kez çeker
 * ve başlık tabanlı canlı aramayı tarayıcıda yürütür.
 */
function iceriklerSayfasiniBaslat() {
    const aramaKutusu = document.getElementById("arama-kutusu");
    const temizleBtn = document.getElementById("temizle-btn");
    const sonucSayaci = document.getElementById("sonuc-sayaci");
    const bosSonuc = document.getElementById("bos-sonuc");
    const yuklemeHatasi = document.getElementById("yukleme-hatasi");
    const icerikListesi = document.getElementById("icerik-listesi");

    if (!aramaKutusu || !icerikListesi) {
        return;
    }

    let tumIcerikler = [];

    function kartlariGoster(liste) {
        icerikListesi.replaceChildren();

        if (sonucSayaci) {
            sonucSayaci.textContent = `${liste.length} içerik gösteriliyor`;
        }

        if (liste.length === 0) {
            if (bosSonuc) {
                bosSonuc.hidden = false;
            }
            return;
        }

        if (bosSonuc) {
            bosSonuc.hidden = true;
        }

        const fragment = document.createDocumentFragment();
        for (const kayit of liste) {
            fragment.appendChild(kartOlustur(kayit));
        }
        icerikListesi.appendChild(fragment);
    }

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

    aramaKutusu.addEventListener("input", icerikleriFiltrele);

    if (temizleBtn) {
        temizleBtn.addEventListener("click", () => {
            aramaKutusu.value = "";
            icerikleriFiltrele();
            aramaKutusu.focus();
        });
    }

    async function verileriYukle() {
        try {
            const yanit = await fetch("/api/icerikler");
            if (!yanit.ok) {
                throw new Error("İçerikler API'den alınamadı.");
            }
            const veri = await yanit.json();
            tumIcerikler = Array.isArray(veri) ? veri : [];
            if (yuklemeHatasi) {
                yuklemeHatasi.hidden = true;
            }
            icerikleriFiltrele();
        } catch (hata) {
            if (sonucSayaci) {
                sonucSayaci.textContent = "0 içerik gösteriliyor";
            }
            if (yuklemeHatasi) {
                yuklemeHatasi.textContent =
                    "İçerikler yüklenirken bir hata oluştu. Lütfen sunucunun çalıştığından emin olun.";
                yuklemeHatasi.hidden = false;
            }
        }
    }

    verileriYukle();
}

/**
 * Ekle sayfasını başlatır: formu API'ye POST ile gönderir,
 * hata/başarı mesajını ve son eklenen içerik önizlemesini yönetir.
 */
function ekleSayfasiniBaslat() {
    const ekleFormu = document.getElementById("ekle-formu");
    if (!ekleFormu) {
        return;
    }

    const baslikInput = document.getElementById("baslik");
    const aciklamaInput = document.getElementById("aciklama");
    const bilgiInput = document.getElementById("bilgi");
    const kaydetBtn = document.getElementById("kaydet-btn");
    const formMesaj = document.getElementById("form-mesaj");
    const sonEklenenBolumu = document.getElementById("son-eklenen-bolumu");
    const sonEklenenKart = document.getElementById("son-eklenen-kart");

    function mesajGoster(metin, tur) {
        if (!formMesaj) {
            return;
        }
        formMesaj.textContent = metin;
        formMesaj.className = `status-message status-${tur}`;
        formMesaj.hidden = false;
    }

    ekleFormu.addEventListener("submit", async (event) => {
        event.preventDefault();

        const baslik = baslikInput ? baslikInput.value.trim() : "";
        const aciklama = aciklamaInput ? aciklamaInput.value.trim() : "";
        const bilgi = bilgiInput ? bilgiInput.value.trim() : "";

        if (!baslik) {
            mesajGoster("Başlık alanı zorunludur.", "error");
            if (baslikInput) {
                baslikInput.focus();
            }
            return;
        }

        if (kaydetBtn) {
            kaydetBtn.disabled = true;
        }

        try {
            const yanit = await fetch("/api/icerikler", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({ baslik, aciklama, bilgi }),
            });

            const sonuc = await yanit.json().catch(() => ({}));

            if (!yanit.ok) {
                mesajGoster(
                    sonuc.hata || "Kayıt eklenirken bir hata oluştu.",
                    "error"
                );
                if (baslikInput) {
                    baslikInput.focus();
                }
                return;
            }

            mesajGoster("Yeni içerik başarıyla kaydedildi.", "success");
            ekleFormu.reset();

            if (sonEklenenKart && sonEklenenBolumu) {
                sonEklenenKart.replaceChildren(kartOlustur(sonuc));
                sonEklenenBolumu.hidden = false;
            }
        } catch (hata) {
            mesajGoster(
                "Sunucuya bağlanılamadı. Lütfen tekrar deneyin.",
                "error"
            );
        } finally {
            if (kaydetBtn) {
                kaydetBtn.disabled = false;
            }
        }
    });
}

document.addEventListener("DOMContentLoaded", () => {
    iceriklerSayfasiniBaslat();
    ekleSayfasiniBaslat();
});
