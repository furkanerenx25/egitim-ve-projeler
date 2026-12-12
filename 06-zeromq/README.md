# ZeroMQ

[Kütüphane sunucusu](../04-python/02-kutuphane/server.py) REP soketiyle 127.0.0.1 üzerinde 5555 numaralı portu dinler. [İstemci](../04-python/02-kutuphane/client.py) REQ soketiyle JSON isteği gönderir ve yanıtı bekler.

Yanıt 1,5 saniye içinde gelmezse arayüz bir uyarı verir. Sunucuyu başlatıp Tümünü listele ile bağlantıyı tekrar deneyebilirsin. Aynı işlemi iki kez yapmamak için önce güncel stoğu kontrol et.

[Kurulum ve deneme adımları](../04-python/02-kutuphane/)
