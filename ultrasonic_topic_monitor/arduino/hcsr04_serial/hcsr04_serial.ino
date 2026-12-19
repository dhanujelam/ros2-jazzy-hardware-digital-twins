/*
 * ROS2 Jazzy Ultrasonic Distance Streamer (Arduino Uno + HC-SR04)
 * Streams distance in centimeters at ~10 Hz over Serial (9600 baud).
 */

static const int TRIG_PIN = 9;
static const int ECHO_PIN = 10;

void setup() {
  Serial.begin(9600);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
}

void loop() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);

  long dur = pulseIn(ECHO_PIN, HIGH, 25000);
  float distCm = (dur == 0) ? -1.0f : (dur * 0.0343f * 0.5f);
  Serial.println(distCm, 2);
  delay(100);
}
