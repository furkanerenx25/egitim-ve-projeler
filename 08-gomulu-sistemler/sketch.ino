#include <Arduino.h>
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd(0x27, 20, 4);
const int sensor = A0;
const int dugme = PA15;  // D7
const int led = PA7;     // D11

void setup() {
  pinMode(dugme, INPUT_PULLUP);
  pinMode(led, OUTPUT);
  pinMode(LED_BUILTIN, OUTPUT);
  analogReadResolution(10);
  analogWriteResolution(8);
  Wire.setSDA(PA10);
  Wire.setSCL(PA9);
  lcd.init();
  lcd.backlight();
  lcd.print("Ortam aydinlatmasi");
}

void loop() {
  int adc = analogRead(sensor);
  bool duraklat = digitalRead(dugme) == LOW;
  int pwm = duraklat ? 0 : adc / 4;
  analogWrite(led, pwm);
  digitalWrite(LED_BUILTIN, pwm > 0 ? HIGH : LOW);

  lcd.setCursor(0, 1);
  lcd.print("ADC: ");
  lcd.print(adc);
  lcd.print("    ");
  lcd.setCursor(0, 2);
  lcd.print("PWM: ");
  lcd.print(pwm);
  lcd.print("   ");
  lcd.setCursor(0, 3);
  lcd.print(duraklat ? "Durduruldu" : "Otomatik  ");
  delay(100);
}
