import json
import math
from time import perf_counter_ns


def kume_oku(veri, ad):
    if not isinstance(veri, dict) or not isinstance(veri.get(ad), list):
        raise ValueError(f"{ad} bir liste olmalı.")
    for sayi in veri[ad]:
        if type(sayi) is int:
            continue
        if type(sayi) is not float or not math.isfinite(sayi):
            raise ValueError(f"{ad} listesinde yalnızca sonlu sayılar olmalı.")
    return set(veri[ad])


def olc(islem, ilk, ikinci):
    baslangic = perf_counter_ns()
    sonuc = islem(ilk, ikinci)
    sure = perf_counter_ns() - baslangic
    return {"sonuc": sorted(sonuc), "sure_ns": sure}


def main():
    dosya = input("Giriş dosyası (ör. input.json) > ").strip()
    try:
        with open(dosya, encoding="utf-8-sig") as kaynak:
            veri = json.load(kaynak)

        a = kume_oku(veri, "A")
        b = kume_oku(veri, "B")
        rapor = {
            "birlesim": olc(set.union, a, b),
            "kesisim": olc(set.intersection, a, b),
            "A-B": olc(set.difference, a, b),
            "B-A": olc(set.difference, b, a),
        }

        with open("output.json", "w", encoding="utf-8") as cikti:
            json.dump(rapor, cikti, indent=2)
        print("Sonuçlar ve süreler output.json dosyasına kaydedildi.")
    except json.JSONDecodeError:
        print("Dosyanın JSON biçimi hatalı.")
    except (OSError, ValueError) as hata:
        print(f"İşlem tamamlanamadı. {hata}")


if __name__ == "__main__":
    main()
