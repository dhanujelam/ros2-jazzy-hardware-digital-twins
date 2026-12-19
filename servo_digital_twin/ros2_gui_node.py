"""
ROS2 Jazzy Servo Digital Twin Node + Tk GUI (0° / 90° / 180° Presets)
---------------------------------------------------------------------
Publishes `sensor_msgs/JointState` (for RViz digital twin) while sending
matching angle commands over USB Serial to the Arduino Uno servo sketch.
"""

from __future__ import annotations

import math
import threading
import tkinter as tk


def run_ros_gui(port: str = "/dev/ttyACM0", baud: int = 115200, dry_run: bool = False) -> None:
    import rclpy
    from rclpy.node import Node
    from sensor_msgs.msg import JointState

    ser = None
    if not dry_run:
        import serial
        ser = serial.Serial(port, baud, timeout=0.5)

    rclpy.init()

    class ServoTwinNode(Node):
        def __init__(self) -> None:
            super().__init__("servo_digital_twin")
            self.pub = self.create_publisher(JointState, "/joint_states", 10)
            self.angle_deg = 90.0
            self.timer = self.create_timer(0.05, self.publish_state)

        def set_angle(self, deg: int) -> None:
            deg = max(0, min(180, int(deg)))
            self.angle_deg = float(deg)
            if ser is not None:
                ser.write(f"{deg}\n".encode("ascii"))
            self.get_logger().info(f"Commanded angle -> {deg} deg")

        def publish_state(self) -> None:
            msg = JointState()
            msg.header.stamp = self.get_clock().now().to_msg()
            msg.name = ["servo_joint"]
            msg.position = [math.radians(self.angle_deg - 90.0)]
            self.pub.publish(msg)

    node = ServoTwinNode()
    spin_thread = threading.Thread(target=rclpy.spin, args=(node,), daemon=True)
    spin_thread.start()

    root = tk.Tk()
    root.title("ROS2 Jazzy Servo Digital Twin")
    root.geometry("340x160")

    label = tk.Label(root, text="Angle: 90°", font=("Segoe UI", 14, "bold"))
    label.pack(pady=12)

    def send(val: int) -> None:
        label.config(text=f"Angle: {val}°")
        node.set_angle(val)

    btn_frame = tk.Frame(root)
    btn_frame.pack(pady=6)
    for preset in (0, 90, 180):
        tk.Button(btn_frame, text=f"{preset}°", width=8, command=lambda v=preset: send(v)).pack(side=tk.LEFT, padx=6)

    slider = tk.Scale(root, from_=0, to=180, orient=tk.HORIZONTAL, length=260, command=lambda v: send(int(v)))
    slider.set(90)
    slider.pack(pady=8)

    try:
        root.mainloop()
    finally:
        if ser is not None:
            ser.close()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--port", default="/dev/ttyACM0")
    p.add_argument("--baud", type=int, default=115200)
    p.add_argument("--dry-run", action="store_true", help="Publish to RViz without hardware connected")
    a = p.parse_args()
    run_ros_gui(a.port, a.baud, a.dry_run)
