"""
ROS2 Jazzy HC-SR04 Ultrasonic Distance Publisher
------------------------------------------------
Reads newline-delimited centimeter readings from Arduino Uno over Serial
and publishes `std_msgs/Float32` messages to `/ultrasonic/distance_cm`.
"""

from __future__ import annotations

import argparse


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", default="/dev/ttyACM0")
    parser.add_argument("--baud", type=int, default=9600)
    args = parser.parse_args()

    import rclpy
    import serial
    from rclpy.node import Node
    from std_msgs.msg import Float32

    ser = serial.Serial(args.port, args.baud, timeout=1.0)
    rclpy.init()

    class UltrasonicPublisher(Node):
        def __init__(self) -> None:
            super().__init__("hcsr04_publisher")
            self.pub = self.create_publisher(Float32, "/ultrasonic/distance_cm", 10)
            self.timer = self.create_timer(0.1, self.tick)

        def tick(self) -> None:
            raw = ser.readline().decode("utf-8", errors="ignore").strip()
            if not raw:
                return
            try:
                val = float(raw)
            except ValueError:
                return
            msg = Float32()
            msg.data = val
            self.pub.publish(msg)

    node = UltrasonicPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        ser.close()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
