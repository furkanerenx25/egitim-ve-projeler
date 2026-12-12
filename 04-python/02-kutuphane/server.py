import json
import re
from pathlib import Path

import zmq

DOSYA = Path(__file__).with_name("ornek.json")


def kucult(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def alan(istek, ad):
    deger = istek.get(ad)
    if not isinstance(deger, str) or not deger.strip():
        raise ValueError(f"{ad.upper()} alanını doldurun.")
    return deger.strip()


def isle(istek):
    if not isinstance(istek, dict):
        raise ValueError("JSON nesnesi gerekli.")
    islem = alan(istek, "islem")
    veri = json.loads(DOSYA.read_text(encoding="utf-8"))
    kitaplar = veri["kitaplar"]
    if islem == "listele":
        return "Katalog güncel.", kitaplar
    if islem == "ara":
        sorgu = kucult(alan(istek, "sorgu"))
        bulunan = [k for k in kitaplar if sorgu in kucult(k["ad"])
                   or sorgu in kucult(k["yazar"])]
        return f"{len(bulunan)} kitap bulundu.", bulunan

    isbn = alan(istek, "isbn").replace("-", "").replace(" ", "").upper()
    kitap = next((k for k in kitaplar if k["isbn"] == isbn), None)
    if islem == "ekle":
        if not re.fullmatch(r"[0-9]{9}[0-9X]|[0-9]{13}", isbn):
            raise ValueError("ISBN 10 veya 13 karakter olmalı.")
        if kitap:
            raise ValueError("Bu ISBN zaten kayıtlı.")
        adet = istek.get("adet")
        if type(adet) is not int or adet < 1:
            raise ValueError("Adet pozitif tam sayı olmalı.")
        kitaplar.append(dict(ad=alan(istek, "ad"), yazar=alan(istek, "yazar"),
                             isbn=isbn, adet=adet, odunc=[]))
        mesaj = "Kitap eklendi."
    elif islem in ("odunc", "iade"):
        if not kitap:
            raise ValueError("Kitap bulunamadı.")
        uye = alan(istek, "uye")
        kayitlar = kitap["odunc"]
        if islem == "odunc":
            if uye in kayitlar:
                raise ValueError("Bu üye kitabı zaten aldı.")
            if kitap["adet"] == 0:
                raise ValueError("Stokta kitap yok.")
            kayitlar.append(uye)
            kitap["adet"] -= 1
            mesaj = "Ödünç verildi."
        else:
            if uye not in kayitlar:
                raise ValueError("Bu üyeye ait ödünç kaydı yok.")
            kayitlar.remove(uye)
            kitap["adet"] += 1
            mesaj = "İade alındı."
    else:
        raise ValueError("Bilinmeyen işlem.")

    gecici = DOSYA.with_suffix(".tmp")
    gecici.write_text(json.dumps(veri, ensure_ascii=False, indent=2), encoding="utf-8")
    gecici.replace(DOSYA)
    return mesaj, kitaplar


def calistir(adres="tcp://127.0.0.1:5555"):
    with zmq.Context.instance().socket(zmq.REP) as soket:
        soket.bind(adres)
        print("Sunucu hazır", adres, flush=True)
        while True:
            try:
                mesaj, kitaplar = isle(soket.recv_json())
                yanit = dict(basari=True, mesaj=mesaj, kitaplar=kitaplar)
            except (KeyError, TypeError, OSError, json.JSONDecodeError):
                yanit = dict(basari=False, mesaj="JSON verisini ve dosya erişimini kontrol edin.")
            except ValueError as hata:
                yanit = dict(basari=False, mesaj=str(hata))
            soket.send_json(yanit)


if __name__ == "__main__":
    calistir()
