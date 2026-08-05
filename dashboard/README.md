# Dashboard Module

| Item | Information |
|------|-------------|
| Module | Dashboard |
| Version | v0.1 |
| Status | 🟡 In Development |
| Owner | Dashboard Team |
| Platform | Laptop (Web Browser) |

---

# 📖 Description

The Dashboard is the Human-Machine Interface (HMI) of the Industrial Visual Inspection System. It provides operators with real-time visualization of inspections, production statistics and system status, while also allowing basic control of the inspection process.

The Dashboard communicates exclusively with the Backend through REST APIs, ensuring a modular and scalable architecture.

---

# 🎯 Objective

Develop an intuitive and responsive web dashboard that enables users to monitor, control and analyze the complete inspection process in real time.

---

# 📂 Directory Structure

```text
dashboard/
│
├── assets/          # Images, icons and static resources
└── frontend/        # Dashboard source code
```

---

# 🏗️ Architecture

The Dashboard is organized into five functional areas:

1. System Status
2. Inspection Results
3. Production Statistics
4. Inspection History
5. System Controls

---

# ⚙️ Main Responsibilities

The Dashboard is responsible for:

- Displaying the current system status.
- Showing the latest inspection result.
- Presenting production statistics.
- Displaying historical inspection records.
- Allowing the operator to start and stop the inspection process.
- Monitoring system performance in real time.

---

# 🖥️ User Interface

## Header

Displays:

- Project Name
- Current Date and Time
- Connection Status

---

## Live Inspection Panel

Displays:

- Current capacitor image
- Inspection result
- Confidence score
- Processing time

---

## Production Statistics

Displays:

- Total inspected capacitors
- Good capacitors
- Defective capacitors
- Inspection accuracy
- Average processing time

---

## System Status

Displays:

- Camera Status
- AI Status
- Conveyor Status
- Backend Status
- Database Status

Each status will be represented with color indicators:

- 🟢 Running
- 🟡 Warning
- 🔴 Error

---

## Inspection History

Displays a table including:

- Inspection ID
- Date
- Time
- Classification
- Confidence
- Processing Time

The table will automatically update after each inspection.

---

## Control Panel

The operator will have access to:

Buttons:

- Start Inspection
- Stop Inspection
- Reset Statistics

Future versions may include:

- Export Results
- Configuration Menu
- Maintenance Mode

---

# 🔄 Workflow

1. Dashboard starts.
2. Connection with Backend is established.
3. System status is displayed.
4. Operator presses Start.
5. Inspection begins.
6. Results are received from Backend.
7. Dashboard updates automatically.
8. Statistics and history are refreshed.

---

# 📡 Communication

Receives information from:

- Backend

Sends commands to:

- Backend

The Dashboard never communicates directly with the AI, Firmware or Database.

---

# 📊 Displayed Information

Inspection Data

- Current capacitor image
- Classification result
- Confidence score
- Processing time

Production Data

- Total inspections
- Good capacitors
- Defective capacitors
- Inspection success rate

System Data

- Camera status
- AI status
- Conveyor status
- Backend status
- Database status

---

# 🛠️ Technologies

- React
- HTML5
- CSS3
- JavaScript
- REST API
- Axios

---

# 📋 Planned Features

| Feature | Status |
|----------|--------|
| Real-Time Dashboard | ✅ Defined |
| Live Inspection Panel | ✅ Defined |
| Statistics Panel | ✅ Defined |
| Inspection History | ✅ Defined |
| System Status Indicators | ✅ Defined |
| Control Panel | ✅ Defined |
| Responsive Interface | 🟡 Pending |

---

# 👨‍💻 Responsible

Dashboard Team

---

# 🔗 Related Modules

- Backend
- Computer Vision
- Artificial Intelligence

---

# 📈 Development Progress

- [x] Dashboard architecture defined
- [x] User interface defined
- [x] Communication flow defined
- [ ] Frontend implementation
- [ ] Backend integration
- [ ] Real-time updates
- [ ] System validation

---

# 📝 Notes

The Dashboard is designed to provide operators with a clear and intuitive overview of the inspection system. It acts as the primary interaction point between the user and the Industrial Visual Inspection System, while maintaining a modular architecture by communicating only with the Backend. This approach simplifies maintenance, improves scalability and allows future integration with additional visualization or reporting features.