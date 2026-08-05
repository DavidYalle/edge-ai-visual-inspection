# Backend Module

| Item | Information |
|------|-------------|
| Module | Backend |
| Version | v0.1 |
| Status | 🟡 In Development |
| Owner | Backend Team |
| Platform | STM32MP257F-DK (Cortex-A35) |

---

# 📖 Description

The Backend module is the central software layer of the Industrial Visual Inspection System. It coordinates communication between the Firmware, Computer Vision, Artificial Intelligence, Database and Dashboard.

It is responsible for receiving inspection results, managing system information, storing historical records and providing real-time data to the Dashboard through REST APIs.

The backend runs on the Cortex-A35 processor under Embedded Linux.

---

# 🎯 Objective

Develop a robust and scalable backend capable of integrating all software modules while providing reliable data management, system monitoring and communication services.

---

# 📂 Directory Structure

```text
backend/
│
├── api/            # REST API endpoints
├── database/       # Database models and connection
└── services/       # Business logic
```

---

# 🏗️ Architecture

The Backend is divided into three layers.

## API Layer

Responsible for:

- Receiving HTTP requests
- Returning JSON responses
- Managing API endpoints

Implemented using:

- FastAPI

---

## Service Layer

Contains all application logic.

Responsibilities:

- Receive AI results
- Validate information
- Generate inspection records
- Calculate statistics
- Coordinate communication between modules

---

## Database Layer

Responsible for:

- Connecting to PostgreSQL
- Saving inspections
- Querying historical records
- Managing system configuration

---

# ⚙️ Main Responsibilities

The Backend is responsible for:

- Managing inspection results.
- Receiving predictions from the AI module.
- Storing inspection history.
- Providing information to the Dashboard.
- Managing system statistics.
- Reporting system status.
- Logging errors and events.

---

# 🔄 Workflow

1. AI module completes inference.
2. Classification result is received.
3. Inspection data is validated.
4. Record is stored in PostgreSQL.
5. Statistics are updated.
6. Dashboard receives updated information.
7. Firmware receives confirmation that inspection has finished.

---

# 📡 Communication

Receives information from:

- Firmware
- Computer Vision
- Artificial Intelligence

Sends information to:

- Dashboard
- PostgreSQL Database

---

# 🗄️ Database

The Backend stores information such as:

Inspection Information

- Inspection ID
- Date
- Time
- Classification Result
- Confidence Score
- Processing Time

System Information

- Current System Status
- Conveyor Status
- Camera Status
- AI Status

Production Statistics

- Total Inspections
- Good Capacitors
- Defective Capacitors
- Detection Accuracy
- Average Processing Time

---

# 🌐 REST API

The backend exposes REST endpoints for the Dashboard.

Example endpoints:

GET

- /status
- /statistics
- /inspections
- /history

POST

- /inspection
- /start
- /stop

Future versions may include additional endpoints as the project evolves.

---

# 🛠️ Technologies

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- AsyncIO
- Uvicorn

---

# 📋 Planned Features

| Feature | Status |
|----------|--------|
| REST API | ✅ Defined |
| PostgreSQL Integration | ✅ Defined |
| Inspection Manager | ✅ Defined |
| Statistics Engine | 🟡 Pending |
| Error Logging | 🟡 Pending |
| Configuration Manager | 🟡 Pending |

---

# 👨‍💻 Responsible

Backend Team

---

# 🔗 Related Modules

- Firmware
- Computer Vision
- Artificial Intelligence
- Dashboard

---

# 📈 Development Progress

- [x] Backend architecture defined
- [x] Communication flow defined
- [x] Database structure defined
- [ ] API implementation
- [ ] Database implementation
- [ ] Statistics module
- [ ] System validation

---

# 📝 Notes

The Backend acts as the central coordinator of the system. Although the Artificial Intelligence module performs the classification, the Backend is responsible for organizing, storing and distributing all information generated during the inspection process. This modular design allows future expansion, such as integrating multiple cameras, additional AI models or cloud synchronization, without affecting the existing architecture.