# Configuration Module

| Item | Information |
|------|-------------|
| Module | Configuration |
| Version | v0.1 |
| Status | 🟡 In Development |
| Owner | Development Team |
| Platform | STM32MP257F-DK / Laptop |

---

# 📖 Description

This module stores all project configuration files required by the software modules. It centralizes configurable parameters, allowing the system to be maintained and updated without modifying the application source code.

---

# 🎯 Objective

Provide a centralized location for all configuration files used throughout the project.

---

# 📂 Directory Structure

```text
config/
```

---

# 🏗️ Architecture

The configuration module manages:

- System parameters
- Camera settings
- AI parameters
- Database configuration
- Backend settings
- Dashboard configuration

---

# ⚙️ Main Responsibilities

- Store configurable parameters.
- Keep configuration files organized.
- Simplify system maintenance.
- Avoid hardcoded values.

---

# 🔄 Workflow

1. System starts.
2. Configuration files are loaded.
3. Parameters are distributed to each module.
4. The system begins normal operation.

---

# 📡 Communication

Provides configuration to:

- Firmware
- Computer Vision
- Artificial Intelligence
- Backend
- Dashboard

---

# 📋 Planned Features

| Feature | Status |
|----------|--------|
| Configuration Structure | ✅ Defined |
| Camera Settings | 🟡 Pending |
| Database Configuration | 🟡 Pending |
| AI Parameters | 🟡 Pending |

---

# 👨‍💻 Responsible

Development Team

---

# 🔗 Related Modules

- Firmware
- Computer Vision
- Artificial Intelligence
- Backend
- Dashboard

---

# 📈 Development Progress

- [x] Module structure defined
- [ ] Configuration files created
- [ ] Validation completed

---

# 📝 Notes

All configurable parameters should be stored in this module to improve maintainability and scalability.