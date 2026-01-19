void setup() {
  Serial.begin(9600); // Must match the Python baudrate
  pinMode(LEFT_MOTOR_PIN, OUTPUT);
  pinMode(RIGHT_MOTOR_PIN, OUTPUT);
}

void loop() {
  if (Serial.available() > 0) {
    char command = Serial.read();
    
    if (command == 'F') {
      // Code to drive both motors forward
    } else if (command == 'L') {
      // Code to stop left motor, drive right motor
    } else if (command == 'S') {
      // Stop all motors
    }
  }
}
