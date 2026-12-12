# Kütüphane yönetim sistemi

İki terminalde de bu klasörü aç. Python 3.12 ile test edildi. İlk kurulumda `python -m pip install -r requirements.txt` çalıştır.

1. İlk terminalde `python server.py` komutunu çalıştır. Sunucu hazır mesajını bekle.
2. İkinci terminalde `python client.py` komutuyla pencereyi aç.
3. Kapatırken önce pencereyi kapat, sonra sunucuyu Ctrl+C ile durdur.

## Örnek kullanım

- Arama alanına **Orwell** yazıp Enter'a bas. **Tümünü listele** ile kataloğa dön.
- Yeni kitap bölümüne **İnce Memed**, **Yaşar Kemal**, **9789750807146** ve **1** girip Ekle'ye bas. ISBN biçimi ve tekrar kontrol edilir. Kontrol basamağı doğrulanmaz.
- Satırı seç, üye numarası olarak **101** gir ve Ödünç ver'e bas. Rafta kalan sayı sıfıra iner. Başka bir üyeye vermeyi denersen stok uyarısı çıkar.
- Satırı tekrar seç. 101 ile İade al'a bas. Rafta yeniden bir kitap görünür.

## Veriler nerede tutuluyor?

İstemci, her işlem için yerel sunucuya ZeroMQ REQ üzerinden bir JSON nesnesi gönderir. Sunucu REP ile isteği alır ve başarı durumu, mesaj ve başarılı işlemlerde kitap listesi döndürür. Örneğin `{"islem":"ara","sorgu":"Orwell"}`.

Yalnızca sunucu `ornek.json` dosyasına yazar. Her kitabın `adet` değeri raftaki sayıyı, `odunc` listesi aktif üye numaralarını tutar. Aynı üye aynı ISBN'den ikinci kopyayı alamaz. Örnek veriler yerel denemeler içindir. Gerçek üye bilgilerini repoya ekleme.

## Kontrol

`python test_kutuphane.py` ayrı bir sunucu açar ve geçici bir katalog üzerinde arayüz düğmelerini sınar. Ana katalog değişmez. Test için 45932, normal kullanım için 5555 numaralı yerel port boş olmalı.
