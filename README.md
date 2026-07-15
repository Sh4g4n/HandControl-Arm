# HandControl-Arm

A 5-finger robotic hand controlled through computer vision and artificial intelligence using Python, OpenCV, MediaPipe, an ESP32, and a PCA9685 servo driver.

## Project Overview

HandControl-Arm is a robotic hand control system that allows real-time finger movement tracking using a webcam.

The system uses computer vision to detect hand gestures, converts them into digital commands, and sends them through a serial connection to an ESP32. The ESP32 then controls five servo motors using a PCA9685 PWM servo driver.


## Features


* Real-time hand tracking through webcam.
* Independent control of five robotic fingers.
* Computer vision-based gesture recognition.
* Serial communication between PC and ESP32.
* Custom servo limits for each finger.
* Low-latency control system.
* Automatic serial connection error handling.


## Hardware


* ESP32 Development Board
* PCA9685 16-channel PWM Servo Driver
* 5 Servo Motors
* Webcam
* External power supply for servos

## Project Structure

```text
HandControl-Arm/
│
├── Main.py
├── robot_arm_firmware.ino
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/USERNAME/HandControl-Arm.git
cd HandControl-Arm
```

Install the required Python libraries:

```bash
pip install -r requirements.txt
```

## Configuration

Before running the program, open `Main.py` and set the correct serial port:

```python
arduino_port = "COM4"
```

Replace `COM4` with the port assigned to your ESP32.

Upload `robot_arm_firmware.ino` to the ESP32 using Arduino IDE.

## Python Dependencies

The project uses:

* OpenCV
* CVZone
* MediaPipe
* PySerial

## ESP32 to PCA9685 Connections

| ESP32   | PCA9685 |
| ------- | ------- |
| GPIO 21 | SDA     |
| GPIO 22 | SCL     |
| GND     | GND     |
| 3.3V    | VCC     |


## Servo Configuration


Each finger uses a dedicated PCA9685 channel with custom movement limits:

| PCA9685 Channel | Finger        | Servo Range |
| --------------- | ------------- | ----------- |
| CH0             | Thumb         | 10–130°     |
| CH1             | Index Finger  | 10–130°     |
| CH2             | Middle Finger | 10–130°     |
| CH3             | Ring Finger   | 50–130°     |
| CH4             | Little Finger | 0–130°      |

## How It Works

1. The webcam captures the user's hand movement.
2. OpenCV, MediaPipe, and CVZone detect the hand landmarks.
3. The finger positions are converted into a digital state:

```text
1,0,1,0,0
```

Where:

* `1` = finger closed
* `0` = finger open

4. The command is transmitted through the serial connection.
5. The ESP32 receives the data and controls the servo motors using the PCA9685.

## Main Files

### Main.py

Responsible for:

* Webcam input.
* Hand tracking.
* Finger state detection.
* Graphical interface.
* Serial communication with ESP32.

### robot_arm_firmware.ino

Responsible for:

* ESP32 firmware.
* Serial command processing.
* PCA9685 initialization.
* Servo motor control.


## License

This project is released under the MIT License.
