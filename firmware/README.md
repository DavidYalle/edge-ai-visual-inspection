# Firmware Module

| Item | Information |
|------|-------------|
| Module | Firmware |
| Version | v0.1 |
| Status | 🟡 In Development |
| Owner | Embedded Systems Team |
| Platform | STM32MP257F-DK |

---

# 📖 Description

This module contains all embedded software developed for the STM32MP257F-DK.

The firmware is divided into two execution environments:

- Cortex-M33 (Real-Time Control)
- Cortex-A35 (Embedded Linux)

Both processors work together to provide deterministic control, image acquisition, Edge AI inference and communication with the Backend.

---

# 🎯 Objective

Develop the embedded software responsible for controlling the complete industrial inspection system.

---

# 📂 Directory Structure

```text
firmware/
│
├── cortex_a35/        # Embedded Linux applications
└── cortex_m33/        # Real-Time firmware
```

---

# 🏗️ Architecture

The firmware is divided into two processors with independent responsibilities.

---

## Cortex-M33

Responsible for:

- Reading the photoelectric sensor.
- Controlling the conveyor motor.
- Generating PWM for speed control.
- Managing Start and Stop operations.
- Synchronizing the inspection sequence.
- Communicating with the Cortex-A35.

---

## Cortex-A35

Responsible for:

- Running Embedded Linux.
- Capturing images.
- Executing Computer Vision.
- Running the AI model.
- Hosting the Backend.
- Managing the PostgreSQL database.
- Communicating with the Dashboard.

---

# ⚙️ Main Responsibilities

The firmware coordinates every hardware operation and software interaction required during the inspection process.

Its responsibilities include:

- Conveyor control.
- Image acquisition synchronization.
- AI execution triggering.
- Backend communication.
- Inspection sequencing.
- System monitoring.

---

# 🔄 Workflow

1. Operator starts the system.
2. Cortex-M33 starts the conveyor.
3. Sensor detects the capacitor.
4. Conveyor stops.
5. Cortex-M33 requests inspection.
6. Cortex-A35 captures the image.
7. Computer Vision preprocesses the image.
8. AI performs inference.
9. Backend stores the result.
10. Dashboard updates.
11. Cortex-A35 notifies completion.
12. Conveyor restarts.

---

# 📡 Communication

Receives:

- Sensor signals.
- Dashboard commands (via Backend).

Sends:

- Camera trigger.
- Inspection request.
- System status.
- Inspection completion.

---

# 📋 Planned Features

| Feature | Status |
|----------|--------|
| Cortex-M33 Architecture | ✅ Defined |
| Cortex-A35 Architecture | ✅ Defined |
| Conveyor Control | ✅ Defined |
| Camera Synchronization | ✅ Defined |
| AI Communication | ✅ Defined |
| Backend Integration | 🟡 Pending |
| Final Integration | 🟡 Pending |

---

# 👨‍💻 Responsible

Embedded Systems Team

---

# 🔗 Related Modules

- Hardware
- Computer Vision
- Artificial Intelligence
- Backend
- Dashboard

---

# 📈 Development Progress

- [x] Firmware architecture defined
- [x] Processor responsibilities defined
- [ ] Cortex-M33 implementation
- [ ] Cortex-A35 implementation
- [ ] Interprocessor communication
- [ ] Hardware integration
- [ ] System validation

---

# 📝 Notes

The firmware follows a heterogeneous multicore architecture that fully exploits the STM32MP257F-DK platform. The Cortex-M33 is dedicated to deterministic real-time control, while the Cortex-A35 executes Linux applications, Computer Vision, Artificial Intelligence and Backend services. This separation improves scalability, maintainability and overall system performance.