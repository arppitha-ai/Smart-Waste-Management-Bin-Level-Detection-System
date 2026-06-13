#include <WiFi.h>

#define TRIG_PIN 5
#define ECHO_PIN 18

const float BIN_HEIGHT = 30.0;

void setup() {
  Serial.begin(115200);

  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
}

void loop() {

  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);

  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);

  digitalWrite(TRIG_PIN, LOW);

  long duration = pulseIn(ECHO_PIN, HIGH);

  float distance = duration * 0.034 / 2;

  float fillPercentage =
      ((BIN_HEIGHT - distance) / BIN_HEIGHT) * 100;

  String status = "Empty";

  if(fillPercentage >= 90)
      status = "Full";
  else if(fillPercentage >= 70)
      status = "Nearly Full";
  else if(fillPercentage >= 30)
      status = "Half Full";

  Serial.println("===============");
  Serial.print("Distance: ");
  Serial.print(distance);
  Serial.println(" cm");

  Serial.print("Fill %: ");
  Serial.println(fillPercentage);

  Serial.print("Status: ");
  Serial.println(status);

  delay(3000);
}