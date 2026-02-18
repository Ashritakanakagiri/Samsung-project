int trigPin = 9;
int echoPin = 10;
int greenLED = 3;
int redLED = 4;

long duration;
int distance;

void setup() {
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  pinMode(greenLED, OUTPUT);
  pinMode(redLED, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  // Clear trigPin
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);

  // Send 10µs pulse
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  // Read echo time
  duration = pulseIn(echoPin, HIGH);

  // Calculate distance (cm)
  distance = duration * 0.034 / 2;

  Serial.println(distance);

  if (distance < 10) {   // If object is near (less than 10 cm)
    digitalWrite(redLED, HIGH);
    digitalWrite(greenLED, LOW);
  } else {               // If object is far
    digitalWrite(redLED, LOW);
    digitalWrite(greenLED, HIGH);
  }

  delay(200);
}
