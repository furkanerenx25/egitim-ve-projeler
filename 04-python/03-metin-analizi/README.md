# Metin analizi, kelime arama ve değiştirme

Bu klasörde `python main.py` komutunu çalıştır. Bir UTF-8 metin dosyasının yolunu gir veya Enter’a basıp metni tek satırda yaz. Ek paket gerekmez.

## Örnek

Sırasıyla `metin.txt`, `kedi`, `e` ve `köpek` gir. İlk metinde 14 kelime ve 3 cümle var. En sık geçen kelime kedi (3 kez). Ortalama kelime uzunluğu 4,50 harf.

Program `operation_report.txt` dosyasına ilk metnin istatistiklerini, arama ve değiştirme sonuçlarını ve üç işlemin sürelerini nanosaniye cinsinden yazar. Kullanıcı yanıtını bekleme süresi ölçülmez.

Değiştirmeyi onaylarsan program yeni metni `guncel_metin.txt` dosyasına yazar. Kaynak dosyayı korur. Onay vermezsen veya eşleşme yoksa önceki çıktı dosyasına dokunmaz. Bu durumda raporda değiştirme süresi sıfır görünür.

## Sayım kuralları

- Harf dizileri kelime sayılır. Sayılar sayılmaz. Ankara’ya gibi kesme işaretiyle ek alan sözcükler tek kelimedir. Uzunluk hesabında yalnızca harfler sayılır.
- Arama Türkçe büyük ve küçük harfleri eşleştirir. KEDİ ve kedi aynı kabul edilir, kediler eşleşmez. Yeni kelime yazıldığı biçimde kullanılır.
- En sık geçen kelimeler eşitse metinde ilk görülen seçilir.
- Nokta, soru işareti, ünlem ve üç nokta cümleleri ayırır. En az bir kelime içeren son bölüm de sayılır. Kısaltmalardaki noktalar da ayırıcı kabul edilir.
