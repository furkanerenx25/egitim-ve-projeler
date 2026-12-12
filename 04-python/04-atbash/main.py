from pathlib import Path
from time import perf_counter_ns

KUCUK = "abcçdefgğhıijklmnoöprsştuüvyz"
BUYUK = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"
TABLO = str.maketrans(KUCUK + BUYUK, KUCUK[::-1] + BUYUK[::-1])


def donustur(giris, cikis, islem):
    with giris.open("r", encoding="utf-8", newline="") as dosya:
        metin = dosya.read()

    baslangic = perf_counter_ns()
    sonuc = metin.translate(TABLO)
    sure = perf_counter_ns() - baslangic

    with cikis.open("w", encoding="utf-8", newline="") as dosya:
        dosya.write(sonuc)

    return f"{islem} | {giris} -> {cikis} | {sure} ns"


def main():
    giris = Path(input("Metin dosyası [input.txt] > ").strip() or "input.txt")
    sifreli = Path("encrypted.txt")
    cozulmus = Path("decrypted.txt")
    rapor = Path("report.txt")

    try:
        for hedef in (sifreli, cozulmus, rapor):
            if hedef.exists() and giris.samefile(hedef):
                print("Giriş dosyası için çıktı dosyalarından farklı bir ad seç.")
                return

        ilk = donustur(giris, sifreli, "Şifreleme")
        ikinci = donustur(sifreli, cozulmus, "Şifre çözme")
        rapor.write_text(ilk + "\n" + ikinci + "\n", encoding="utf-8")
        print(ilk)
        print(ikinci)
    except UnicodeDecodeError:
        print("Giriş dosyasını UTF-8 olarak kaydet.")
    except OSError as hata:
        print(f"Dosya işlemi başarısız oldu. {hata}")


if __name__ == "__main__":
    main()
