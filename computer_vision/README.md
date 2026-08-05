# Computer Vision Module

| Item | Information |
|------|-------------|
| Module | Computer Vision |
| Version | v0.1 |
| Status | 🟡 In Development |
| Owner | Computer Vision Team |
| Platform | STM32MP257F-DK |

---

# 📖 Description

This module is responsible for acquiring, processing and preparing images before they are analyzed by the Artificial Intelligence model.

It ensures that every captured image has sufficient quality for accurate inspection by applying preprocessing techniques such as resizing, color conversion and normalization.

---

# 🎯 Objective

Develop a reliable image acquisition and preprocessing pipeline that provides high-quality images for the AI inference stage.

---

# 📂 Directory Structure

```text
computer_vision/
│
├── calibration/      # Camera calibration
├── capture/          # Image acquisition
├── opencv/           # OpenCV algorithms
└── preprocessing/    # Image preprocessing
```

---

# 🏗️ Architecture

The Computer Vision module consists of four stages:

1. Image Acquisition
2. Camera Calibration
3. Image Preprocessing
4. Image Delivery to AI

---

# ⚙️ Main Responsibilities

## Image Acquisition

- Capture images from the USB camera.
- Ensure stable image quality.
- Synchronize image capture with the conveyor.

---

## Camera Calibration

- Correct lens distortion.
- Define the inspection region.
- Maintain consistent image positioning.

---

## Image Preprocessing

- Resize images.
- Convert color spaces if required.
- Apply noise reduction.
- Normalize image quality.

---

## AI Interface

Prepare the processed image before sending it to the AI inference module.

---

# 🔄 Workflow

1. Conveyor stops.
2. Camera captures the image.
3. Image quality is verified.
4. Preprocessing is applied.
5. Processed image is sent to the AI module.
6. AI returns the inspection result.

---

# 📡 Communication

Receives:

- Capture request from Firmware.

Sends:

- Processed image to AI.
- Image status to Backend.

---

# 📋 Planned Features

| Feature | Status |
|----------|--------|
| Camera Capture | ✅ Defined |
| Camera Calibration | 🟡 Pending |
| Image Preprocessing | 🟡 Pending |
| Image Quality Validation | 🟡 Pending |
| AI Interface | ✅ Defined |

---

# 👨‍💻 Responsible

Computer Vision Team

---

# 🔗 Related Modules

- Hardware
- Firmware
- AI
- Backend

---

# 📈 Development Progress

- [x] Module architecture defined
- [x] Image acquisition pipeline defined
- [ ] Camera calibration
- [ ] Image preprocessing
- [ ] AI integration
- [ ] Validation with real capacitors

---

# 📝 Notes

This module works with a USB camera installed above the conveyor belt. Images are captured only when the Cortex-M33 stops the conveyor after detecting an electrolytic capacitor with the photoelectric sensor.