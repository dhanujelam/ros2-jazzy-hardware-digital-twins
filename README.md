# ROS2 Jazzy Hardware-in-the-Loop & Digital Twins

![ROS2](https://img.shields.io/badge/ROS2-Jazzy_Jalisco-22314E?logo=ros&logoColor=white)
![OS](https://img.shields.io/badge/OS-Ubuntu_Linux-E95420?logo=ubuntu&logoColor=white)
![Hardware](https://img.shields.io/badge/Hardware-Arduino_UNO_%2B_Servo_%2F_HC--SR04-00878F)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

Two **ROS2 Jazzy** hardware-in-the-loop projects connecting physical **Arduino Uno** circuits over USB Serial to ROS2 topics and **RViz** digital-twin visualization:

1. **Servo Motor Digital Twin (`servo_digital_twin/`):** Custom Python GUI (`0°`, `90°`, `180°` presets + continuous slider) driving a physical servo motor (`C++`) and publishing synchronized `/joint_states` to RViz.
2. **Real-Time Ultrasonic Distance Publisher (`ultrasonic_topic_monitor/`):** Streams `HC-SR04` distance readings over Serial into a ROS2 publisher-subscriber topic (`/ultrasonic/distance_cm`).

> **Provenance & Training:** Recreated reference codebase matching the ROS2 Jazzy projects showcased on LinkedIn (`Ubuntu Linux` + `Arduino Uno` + `Serial`). Supported by hands-on completion of the **IoT-Robotics-ROS 2-Day Workshop** (`Vol. 28`, **Techobytes Technologies × eDC IIT Delhi**, `Jul 11–12, 2026`, venue: IITMRP Chennai · ID: `TB-TWS'26-VOL-28-ROS-023`).

---

## Quick Start (Ubuntu + ROS2 Jazzy)

```bash
source /opt/ros/jazzy/setup.bash
pip install pyserial

# 1. Servo Digital Twin (add --dry-run without hardware)
python3 servo_digital_twin/ros2_gui_node.py --port /dev/ttyACM0

# 2. Ultrasonic Topic Publisher
python3 ultrasonic_topic_monitor/ultrasonic_publisher.py --port /dev/ttyACM0
ros2 topic echo /ultrasonic/distance_cm
```

## License
MIT License — see [LICENSE](LICENSE).
