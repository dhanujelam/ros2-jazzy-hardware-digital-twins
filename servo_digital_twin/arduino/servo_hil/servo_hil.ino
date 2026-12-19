/*
 * ROS2 Jazzy Hardware-in-the-Loop Servo Controller (Arduino Uno)
 * Receives angle commands ("0\n", "90\n", "180\n", or any 0-180 integer) over
 * USB Serial (115200 baud), drives the physical servo, and echoes ACK angles
 * so ROS2/RViz stays synchronized as a Digital Twin.
 */

#include <Servo.h>

static const int SERVO_PIN = 9;
Servo actuator;
int currentAngle = 90;

void setup() {
  Serial.begin(115200);
  actuator.attach(SERVO_PIN);
  actuator.write(currentAngle);
  Serial.println("READY:90");
}

void loop() {
  if (!Serial.available()) return;
  String line = Serial.readStringUntil('\n');
  line.trim();
  if (line.length() == 0) return;

  int target = line.toInt();
  if (target < 0) target = 0;
  if (target > 180) target = 180;
  currentAngle = target;
  actuator.write(currentAngle);
  Serial.print("ANGLE:");
  Serial.println(currentAngle);
}
