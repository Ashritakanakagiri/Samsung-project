int pirPin = 7;     // PIR sensor output pin
int ledPin = 13;   // LED pin

void setup() {
  pinMode(pirPin, INPUT);
  pinMode(ledPin, OUTPUT);
}

void loop() {
  int motion = digitalRead(pirPin);

  if (motion == HIGH) {      // Motion detected
    digitalWrite(ledPin, HIGH);
  } else {                   // No motion
    digitalWrite(ledPin, LOW);
  }
}
