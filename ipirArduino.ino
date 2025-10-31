// ==============================
// Dual Motor + Ultrasonic Control
// ==============================

// Motor driver pins
const int STBY = 10;   // Standby (must be HIGH to run motors)

// Motor A pins
const int PWMA = 3;    // Speed control (PWM)
const int AIN1 = 9;    // Direction
const int AIN2 = 8;    // Direction

// Motor B pins
const int PWMB = 5;    // Speed control (PWM)
const int BIN1 = 11;   // Direction
const int BIN2 = 12;   // Direction

// Ultrasonic sensor pins
const int trigPin = 4;
const int echoPin = 6;

// Variables
float duration, distance;

// ==============================
// Function Definitions
// ==============================

// Move a single motor
void moveMotor(int pwmPin, int in1, int in2, int speed, bool forward) {
  digitalWrite(in1, forward ? HIGH : LOW);
  digitalWrite(in2, forward ? LOW : HIGH);
  analogWrite(pwmPin, speed);
}

// Stop all motors
void stopMotors() {
  digitalWrite(STBY, LOW);  // Disable motor driver
  analogWrite(PWMA, 0);
  analogWrite(PWMB, 0);
}

// Measure distance using ultrasonic sensor
float getDistance() {
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);

  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  duration = pulseIn(echoPin, HIGH);
  return (duration * 0.0343) / 2;  // Convert to cm
}

// ==============================
// Setup
// ==============================
void setup() {
  pinMode(STBY, OUTPUT);
  pinMode(PWMA, OUTPUT);
  pinMode(AIN1, OUTPUT);
  pinMode(AIN2, OUTPUT);
  pinMode(PWMB, OUTPUT);
  pinMode(BIN1, OUTPUT);
  pinMode(BIN2, OUTPUT);

  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);

  Serial.begin(9600);
  Serial.println("System ready!");
}

// ==============================
// Main Loop
// ==============================
void loop() {
  distance = getDistance();

  Serial.print("Distance: ");
  Serial.print(distance);
  Serial.println(" cm");

  if (distance < 10) {
    Serial.println("⚠️ Object too close — stopping motors!");
     stopMotors();
  } else {
    // Enable motors
    digitalWrite(STBY, HIGH);
    // Move both motors forward
    moveMotor(PWMA, AIN1, AIN2, 255, true);
    moveMotor(PWMB, BIN1, BIN2, 225, true);
  }

  delay(100);  // Check every 100 ms
}
