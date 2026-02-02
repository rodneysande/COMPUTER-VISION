// Define the pins for the 5 LEDs
int ledPins[] = {2, 3, 4, 5, 6};

void setup() {
  // Start Serial communication at 9600 baud
  Serial.begin(9600);
  
  // Set all LED pins as OUTPUT
  for (int i = 0; i < 5; i++) {
    pinMode(ledPins[i], OUTPUT);
  }
}

void loop() {
  // Check if Python has sent any data
  if (Serial.available() > 0) {
    // Read the incoming byte (the finger count)
    int fingerCount = Serial.read() - '0'; // Convert char '3' to integer 3

    // Turn LEDs on or off based on the count
    for (int i = 0; i < 5; i++) {
      if (i < fingerCount) {
        digitalWrite(ledPins[i], HIGH); // Turn ON
      } else {
        digitalWrite(ledPins[i], LOW);  // Turn OFF
      }
    }
  }
}