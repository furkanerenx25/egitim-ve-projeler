# Ortam ışığına göre LED parlaklığı

[Wokwi simülasyonunu aç](https://wokwi.com/projects/483220649031774209) · [Tarayıcı modelini aç](https://htmlpreview.github.io/?https://github.com/furkanerenx25/egitim-ve-projeler/blob/main/08-gomulu-sistemler/simulasyon.html) · [Devre dosyası](diagram.json) · [Kart kodu](sketch.ino)

Işık azaldığında sensörün analog çıkışı yükselir. STM32, 10 bitlik okumayı dörde bölerek 0–255 aralığında bir PWM değeri üretir. D7 düğmesini basılı tutunca LED söner. Bırakınca parlaklık yeniden sensöre göre ayarlanır. Karttaki LED, PWM sıfırdan büyükken yanar. LCD, sensör değerini, PWM çıkışını ve çalışma durumunu gösterir.

## Deneme

Tarayıcı modeli açılmazsa [simulasyon.html](simulasyon.html) dosyasını indirip tarayıcıda aç. Kaydırıcı ADC değerini temsil eder. Bu model hesaplamayı gösterir. STM32 yazılımını çalıştırmaz.

| ADC | Düğme | PWM | Kart LED’i |
|---:|---|---:|---|
| 0 | Serbest | 0 | Sönük |
| 512 | Serbest | 128 | Açık |
| 1023 | Serbest | 255 | Açık |
| 1023 | Basılı | 0 | Sönük |

## Wokwi testi

[Projeyi aç](https://wokwi.com/projects/483220649031774209) ve yeşil başlat düğmesine bas. Sensöre tıklayıp ışık kaydırıcısını değiştir. Mavi düğmeyi basılı tutunca LED söner. Bırakınca otomatik aydınlatma geri gelir.

| Işık (lux) | Düğme | LCD’de ADC | PWM |
|---:|---|---:|---:|
| 0,17 | Serbest | 1011 | 252 |
| 0,17 | Basılı | 1011 | 0 |
| 79.433 | Serbest | 9 | 2 |

## STM32 simülasyonu

[Eğitimdeki Wokwi başlangıç devresi](https://wokwi.com/projects/365421666018061313) Nucleo C031C6 ve I2C LCD içerir. Bu klasördeki sürüm sensör, düğme ve harici LED de içerir.

- Wokwi web editöründe başlangıç projesinin bir kopyasında bu klasördeki `sketch.ino`, `diagram.json` ve `libraries.txt` içeriklerini kullan. LCD kütüphanesi LiquidCrystal I2C. Simülasyonu başlatıp ışık sensörünün lux ayarını değiştir.
- Yerel seçenek olarak bu klasörü VS Code'da PlatformIO ve Wokwi Simulator eklentileriyle aç. `pio run` ile derle. Komut paletinden **Wokwi: Start Simulator** çalıştır. Yapılandırma [wokwi.toml](wokwi.toml) dosyasındadır.

## Bağlantı şeması

| Parça | Nucleo bağlantısı |
|---|---|
| Işık sensörü | AO → A0, VCC → 3V3.2, GND → GND |
| Düğme | D7 (PA15) ile GND arasına, dahili pull-up aktif |
| Turuncu LED | D6 (PB5) → 330 Ω → anot, katot → GND |
| Kart LED’i | PA5, dijital çıkış |
| LCD 20×4 | SDA → D2 (PA10), SCL → D8 (PA9), VCC → 5V, GND → GND |

LCD adresi 0x27. Ekran her 100 ms civarında yenilenir. Hesaplama tam sayı bölmesi kullandığı için 0–3 aralığındaki okumaların hepsi PWM 0 verir.
