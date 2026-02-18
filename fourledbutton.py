int led1 = 2;
int led2 = 3;
int led3 = 4;
int led4 = 5;
int button = 7;

void setup() {
  pinMode(led1, OUTPUT);
  pinMode(led2, OUTPUT);
  pinMode(led3, OUTPUT);
  pinMode(led4, OUTPUT);
  
  pinMode(button, INPUT_PULLUP);  // Internal pull-up resistor
}

void loop() {
  if (digitalRead(button) == LOW) {  // Button pressed
    digitalWrite(led1, HIGH);
    digitalWrite(led2, HIGH);
    digitalWrite(led3, HIGH);
    digitalWrite(led4, HIGH);
  } else {  // Button not pressed
    digitalWrite(led1, LOW);
    digitalWrite(led2, LOW);
    digitalWrite(led3, LOW);
    digitalWrite(led4, LOW);
  }
}
