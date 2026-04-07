#include "DHT.h"

#define DHTPIN 2
#define DHTTYPE DHT11

DHT dht(DHTPIN, DHTTYPE);

void setup() {
  Serial.begin(9600);
  dht.begin();
  randomSeed(analogRead(A0));
  Serial.println("{\"status\":\"iniciando\"}");
}

void loop() {
  float temp = dht.readTemperature();
  float umid = dht.readHumidity();
  float pressao = 1000.0 + (float)(random(0, 250)) / 10.0;

  if (isnan(temp) || isnan(umid)) {
    temp = 20.0 + (float)(random(0, 150)) / 10.0;  
    umid = 40.0 + (float)(random(0, 500)) / 10.0;  
    Serial.print("{");
    Serial.print("\"temperatura\":"); Serial.print(temp, 1);
    Serial.print(",\"umidade\":"); Serial.print(umid, 1);
    Serial.print(",\"pressao\":"); Serial.print(pressao, 1);
    Serial.print(",\"localizacao\":\""); Serial.print(LOCALIZACAO); Serial.print("\"");
    Serial.print(",\"simulado\":true");
    Serial.println("}");
  } else {
    Serial.print("{");
    Serial.print("\"temperatura\":"); Serial.print(temp, 1);
    Serial.print(",\"umidade\":"); Serial.print(umid, 1);
    Serial.print(",\"pressao\":"); Serial.print(pressao, 1);
    Serial.print(",\"localizacao\":\""); Serial.print(LOCALIZACAO); Serial.print("\"");
    Serial.println("}");
  }

  delay(5000);
}
