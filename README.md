# 🦾 Automated In-Pipe Inspection Robot (Arduino + Python Interface)

This project is an **AI-powered pipe inspection robot** designed to detect **corrosion** inside 200–300 mm steel pipes.
The robot integrates **Arduino Uno**, **Raspberry Pi**, and **Python-based control interface** for live monitoring and remote control through a **shared Wi-Fi network**.
![model](https://github.com/user-attachments/assets/64ff6845-7dab-4e06-9385-8d86ccf0825a)


https://github.com/user-attachments/assets/4188e783-d1f6-4459-a18f-ed718082386e


---

## ⚙️ 1. System Overview

The system consists of:

* **Arduino Uno** for motor and sensor control.
* **Raspberry Pi 5** for camera processing and AI (YOLOv8) inference.
* **Python interface** (Flask or Streamlit) for real-time control and visualization from your phone or laptop.

---

## 🧰 2. Prerequisites

Before starting, ensure you have the following:

* Arduino Uno with all sensors and motor driver connected.
* Raspberry Pi (with camera module connected and working).
* Computer (for initial setup).
* Both Pi and controlling device **connected to the same Wi-Fi network** (e.g., your phone hotspot).

---

## 🧪 3. Setup Instructions

### **Step 1 – Create and Activate a Python Environment**

```bash
# Create a virtual environment
python3 -m venv pipebot_env

# Activate it
source pipebot_env/bin/activate   # (Linux/Mac)
pipebot_env\Scripts\activate      # (Windows)
```

---

### **Step 2 – Install Required Packages**

```bash
pip install pyserial flask opencv-python ultralytics streamlit
```

> 💡 *`pyserial` is for Arduino communication, `opencv-python` for camera feed, `ultralytics` for YOLOv8, and `flask` or `streamlit` for dashboard visualization.*

---

### **Step 3 – Connect Arduino**

1. Plug your Arduino Uno into the Raspberry Pi (or computer) via USB.
2. Note the serial port name:

   ```bash
   ls /dev/tty*
   ```

   You’ll likely see something like `/dev/ttyUSB0` or `/dev/ttyACM0`.
3. Update this port name inside your Python script (e.g., `serial.Serial('/dev/ttyACM0', 9600)`).

---

### **Step 4 – Upload Arduino Code**

1. Open **Arduino IDE**.
2. Select:

   ```
   Tools → Board → Arduino Uno
   Tools → Port → (Your Arduino port)
   ```
3. Upload your control sketch (e.g., motor and sensor control code).
   Example snippet:

   ```cpp
   const int trigPin = 9;
   const int echoPin = 10;
   const int motorA = 5;
   const int motorB = 6;
   void setup() {
     pinMode(trigPin, OUTPUT);
     pinMode(echoPin, INPUT);
     pinMode(motorA, OUTPUT);
     pinMode(motorB, OUTPUT);
     Serial.begin(9600);
   }
   ```

---

### **Step 5 – Connect to Same Network**

* Ensure **Raspberry Pi** and **your phone/laptop** are on the **same Wi-Fi or mobile hotspot**.
* This allows you to control the robot remotely and view live visuals from your phone.

---

### **Step 6 – Run the Control Interface**

Run your Python script on the Pi or your laptop:

```bash
python app.py
```

If using Streamlit:

```bash
streamlit run dashboard.py
```

Then open the link in your phone or browser:

```
http://<your_pi_ip>:5000
```

✅ You can now:

* Control the robot’s movement (Forward, Reverse, Left, Right, Stop).
* View live camera feed.
* See corrosion detection overlays from YOLOv8.
* Monitor distance and tilt from ultrasonic and IMU sensors.

---

## 🧠 7. Notes and Tips

* Keep your robot and control device within Wi-Fi range.
* Always power the motors with sufficient battery voltage (~11.1V Li-ion pack).
* To stop the robot instantly, press **CTRL + C** on your terminal.

---

## 📱 Example Usage Flow

1. Power the robot → Arduino initializes.
2. Connect both Pi and phone to hotspot.
3. Run the Python dashboard.
4. Control robot via your phone browser and view corrosion detection in real-time.

