# Kümelerle temel işlemler

Bu klasörde Python 3.7 veya daha yeni bir sürümle `python main.py` komutunu çalıştır. Dosya adı sorulduğunda `input.json` yaz. Ek paket gerekmez.

Giriş dosyasında A ve B adında iki sayı listesi olmalı. Listeler kümeye çevrilince tekrar eden sayılar tek kez yer alır. Örneğin A listesindeki iki tane 2, sonuçta bir kez görünür.

| İşlem | Örnek sonuç |
| --- | --- |
| Birleşim | 1, 2, 3, 4, 5, 6 |
| Kesişim | 3, 5 |
| A − B | 1, 2 |
| B − A | 4, 6 |

Her başarılı çalıştırma `output.json` dosyasını yeniler. Her işlemin süresi `sure_ns` alanında nanosaniye olarak tutulur ve çalıştırmalar arasında değişebilir. Sıralama ve dosyaya yazma süreleri ölçüme dahil edilmez.
