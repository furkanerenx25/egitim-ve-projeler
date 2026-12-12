import re
from collections import Counter
from pathlib import Path
from time import perf_counter_ns

KELIME = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*")
RAPOR = Path("operation_report.txt")
CIKTI = Path("guncel_metin.txt")


def kucult(metin):
    return metin.replace("I", "ı").replace("İ", "i").lower().replace("’", "'")


def analiz(metin):
    kelimeler = KELIME.findall(kucult(metin))
    sayi = len(kelimeler)
    en_sik, adet = Counter(kelimeler).most_common(1)[0] if sayi else ("Yok", 0)
    cumle = sum(bool(KELIME.search(parca)) for parca in re.split(r"[.!?…]+", metin))
    harf = sum(len(k.replace("'", "")) for k in kelimeler)
    ortalama = harf / sayi if sayi else 0
    return [
        f"Kelime sayısı: {sayi}",
        f"En sık kelime: {en_sik} ({adet} kez)",
        f"Cümle sayısı: {cumle}",
        f"Ortalama kelime uzunluğu: {ortalama:.2f}",
    ]


def kelime_al(soru):
    while True:
        kelime = input(soru).strip()
        if KELIME.fullmatch(kelime):
            return kelime
        print("Tek bir kelime girin.")


def main():
    yol = input("Dosya yolu (metni kendiniz yazmak için Enter): ").strip()
    if yol:
        kaynak = Path(yol)
        if kaynak.resolve() in (RAPOR.resolve(), CIKTI.resolve()):
            print("Kaynak olarak farklı bir dosya seçin.")
            return
        metin = kaynak.read_text(encoding="utf-8-sig")
    else:
        metin = input("Metin: ")

    basla = perf_counter_ns()
    satirlar = analiz(metin)
    analiz_ns = perf_counter_ns() - basla
    print("\n".join(satirlar))

    aranan = kelime_al("Aranan kelime: ")
    basla = perf_counter_ns()
    hedef = kucult(aranan)
    bulunan = [m for m in KELIME.finditer(metin) if kucult(m.group()) == hedef]
    arama_ns = perf_counter_ns() - basla
    print(f"{len(bulunan)} eşleşme bulundu.")

    yeni = "Yok"
    degisen = 0
    degisim_ns = 0
    durum = "Eşleşme yok" if not bulunan else "Değiştirme seçilmedi"
    if bulunan and input("Tümünü değiştirmek ister misiniz? (e/h): ").strip().lower() in ("e", "evet"):
        yeni = kelime_al("Yeni kelime: ")
        basla = perf_counter_ns()
        parcalar = []
        konum = 0
        for m in bulunan:
            parcalar.append(metin[konum:m.start()])
            parcalar.append(yeni)
            if m.group() != yeni:
                degisen += 1
            konum = m.end()
        parcalar.append(metin[konum:])
        sonuc = "".join(parcalar)
        degisim_ns = perf_counter_ns() - basla
        CIKTI.write_text(sonuc, encoding="utf-8")
        durum = f"Kaydedildi: {CIKTI}"

    satirlar.extend([
        f"Aranan kelime: {aranan}", f"Eşleşme sayısı: {len(bulunan)}",
        f"Yeni kelime: {yeni}", f"Değiştirilen kelime sayısı: {degisen}",
        durum, f"Analiz süresi: {analiz_ns} ns", f"Arama süresi: {arama_ns} ns",
        f"Değiştirme süresi: {degisim_ns} ns",
    ])
    RAPOR.write_text("\n".join(satirlar) + "\n", encoding="utf-8")
    print(durum)
    print(f"Rapor: {RAPOR}")


if __name__ == "__main__":
    try:
        main()
    except UnicodeDecodeError:
        print("Metin dosyasını UTF-8 olarak kaydedin.")
    except OSError as hata:
        print(f"Dosya hatası: {hata}")
