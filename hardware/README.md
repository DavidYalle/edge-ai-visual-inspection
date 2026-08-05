# Hardware Module

| Item | Information |
|------|-------------|
| Module | Hardware |
| Version | v0.1 |
| Status | 🟡 In Development |
| Owner | Hardware Team |
| Platform | Industrial Inspection System |

---

# 📖 Description

This module contains all the hardware resources required to build the **Industrial Visual Inspection System with Edge AI**.

The hardware is responsible for transporting the capacitors, acquiring images, providing illumination, powering the system and connecting all electronic devices.

---

# 🎯 Objective

Design, assemble and validate the complete hardware platform used by the inspection system.

---

# 📂 Directory Structure

```text
hardware/
│
├── bill_of_materials/     # Bill of Materials (BOM)
├── components/            # Component information
├── datasheets/            # Manufacturer datasheets
├── mechanical/            # Mechanical designs and supports
└── wiring/                # Electrical wiring diagrams
```

---

# 🏗️ Architecture

The hardware is composed of the following subsystems:

- STM32MP257F-DK Development Board
- USB Camera
- Conveyor Belt
- Photoelectric Sensor
- DC Gear Motor
- Motor Driver
- LED Ring Light
- Power Supply
- User Controls

---

# ⚙️ Main Responsibilities

## Processing Unit

**STM32MP257F-DK**

Responsible for:

- Running the AI model.
- Processing captured images.
- Executing the Backend.
- Hosting communication with the Dashboard.
- Coordinating the inspection process.

---

## Vision System

Components:

- USB Camera
- Camera Support

Responsible for:

- Capturing capacitor images.
- Maintaining a stable inspection position.

---

## Conveyor System

Components:

- JGA25-370B 12V DC Gear Motor
- Conveyor Belt
- Mechanical Supports

Responsible for:

- Moving capacitors.
- Positioning the capacitor for inspection.

---

## Detection System

Component:

- Photoelectric Sensor

Responsible for:

- Detecting when a capacitor reaches the inspection area.

---

## Motor Control

Component:

- TB6612FNG Motor Driver

Responsible for:

- Driving the DC motor.
- Controlling conveyor direction and speed.

---

## Lighting System

Component:

- LED Ring Light

Responsible for:

- Providing uniform illumination.
- Reducing shadows.
- Improving image quality.

---

## Power System

Components:

- 12V Power Supply
- USB Power (STM32 during development)

Responsible for supplying power to the complete system.

---

## User Controls

Buttons:

- Start
- Stop

Optional:

- Emergency Stop

Indicators:

- Power LED
- Running LED
- Fault LED (optional)

---

# 🔄 Workflow

1. The conveyor moves the capacitor.
2. The photoelectric sensor detects the capacitor.
3. The Cortex-M33 stops the motor.
4. The USB camera captures the image.
5. The Cortex-A35 performs AI inference.
6. The Backend stores the inspection.
7. The Dashboard updates.
8. The conveyor resumes movement.

---

# 📡 Communication

Receives:

- Start and Stop commands from the Dashboard (through Backend/Firmware).

Sends:

- Sensor status.
- Camera images.
- Hardware status.

---

# 📋 Planned Features

| Feature | Status |
|----------|--------|
| Hardware Architecture | ✅ Defined |
| Component Selection | ✅ Defined |
| Conveyor System | ✅ Defined |
| Vision System | ✅ Defined |
| Electrical Wiring | 🟡 Pending |
| Mechanical Assembly | 🟡 Pending |
| Final Validation | 🟡 Pending |

---

# 👨‍💻 Responsible

Hardware Team

---

# 🔗 Related Modules

- Firmware
- Computer Vision
- Artificial Intelligence
- Backend

---

# 📈 Development Progress

- [x] Hardware architecture defined
- [x] Main components selected
- [ ] Mechanical assembly
- [ ] Electrical wiring
- [ ] Hardware validation
- [ ] Final integration

---

# 📝 Notes

The hardware architecture has been designed to provide a modular, scalable and reliable inspection platform. Future versions may incorporate additional sensors, higher-speed conveyors or automatic sorting mechanisms without requiring major architectural changes.