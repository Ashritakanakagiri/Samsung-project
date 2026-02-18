const int ledPin = 13;  // LED connected to pin 13

void setup() {
  pinMode(ledPin, OUTPUT);  // Set pin as output
}

void loop() {
  digitalWrite(ledPin, HIGH); // Turn LED ON
  delay(500);                 // Wait 0.5 seconds
  digitalWrite(ledPin, LOW);  // Turn LED OFF
  delay(500);                 // Wait 0.5 seconds
}
