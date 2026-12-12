# Türkçe Atbash şifreleme

Atbash, alfabedeki ilk harfi son harfle, ikinci harfi sondan ikinci harfle eşleştirir. Türk alfabesinde A ile Z, B ile Y ve Ç ile Ü yer değiştirir. Aynı işlemi iki kez uygulayınca ilk metin geri gelir.

## Çalıştırma

Bu klasörde Python 3.7 veya üzeriyle `python main.py` komutunu çalıştır. Örnek metni kullanmak için Enter’a bas veya başka bir UTF-8 metin dosyasının yolunu gir.

Program önce `encrypted.txt` dosyasına şifreli metni yazar. Ardından bu dosyayı okuyup çözdüğü metni `decrypted.txt` dosyasına kaydeder. Her çalıştırmada bu iki dosya ve `report.txt` yenilenir.

Büyük ve küçük harfler ayrı ayrı eşleşir. Örneğin `Çay!` önce `Üzb!`, sonra tekrar `Çay!` olur. Türk alfabesinde bulunmayan karakterler, sayılar, boşluklar ve noktalama işaretleri değişmez.

`report.txt` her iki işlemin giriş ve çıkış dosyalarını ve dönüşüm sürelerini nanosaniye cinsinden gösterir. Dosya okuma ve yazma süreleri ölçüme dahil edilmez.
