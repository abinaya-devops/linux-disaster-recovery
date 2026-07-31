# Linux Disaster Recovery System

A production-inspired Linux Disaster Recovery System built using Bash, Python, Flask, Docker, and Linux automation.

This project automates backup creation, backup verification, restoration, scheduling, email notifications, and provides a real-time web dashboard for monitoring backup operations.

---

## Project Highlights

- Automated Linux Disaster Recovery Solution
- Production-inspired DevOps Project
- Real-time Flask Dashboard
- Live AJAX Updates
- Docker Container Support
- Configurable Backup Settings
- Cron-based Scheduled Backups
- Backup Verification
- Email Notifications
- Backup Timeline Visualization
- Interactive Chart.js Dashboard

## Features

- Automated Linux Backup
- Backup Verification
- Backup Restore
- Configurable Backup Settings (`config.conf`)
- Scheduled Backups using Cron
- Email Notifications
- Backup History
- Restore History
- Live Flask Dashboard
- AJAX Auto Refresh
- Backup Progress Timeline
- Chart.js Backup Size Visualization
- Docker Support

---

## Technologies Used

- Linux
- Bash
- Python
- Flask
- HTML
- CSS
- JavaScript
- Chart.js
- Docker
- Cron
- Git
- GitHub

---

## Project Structure

```
linux-disaster-recovery/
│
├── app.py
├── backup.sh
├── restore.sh
├── scheduler.sh
├── verify_backup.sh
├── config.conf
├── send_email.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── templates/
├── static/
├── backups/
├── restored/
└── README.md
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/abinaya-devops/linux-disaster-recovery.git
```

Move into project

```bash
cd linux-disaster-recovery
```

Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python3 app.py
```

---

## Docker

Build and Run

```bash
docker compose up --build
```

---

## Backup

Run backup manually

```bash
./backup.sh
```

---

## Restore

```bash
./restore.sh
```

---

## Configuration

All project settings can be configured using

```
config.conf
```

Example

```
SOURCE_DIR=.
BACKUP_DIR=backups
EMAIL_ENABLED=true
RETENTION_DAYS=7
```

---

## Dashboard

The dashboard provides

- Backup Status
- Backup Timeline
- Backup History
- Restore History
- Backup Size Graph
- System Information
- Recent Events

---

## Future Improvements

- AWS S3 Backup Integration
- Incremental Backup
- Backup Encryption
- Multi-Server Backup Support
- User Authentication

---

---

## Screenshots

### Dashboard

![Dashboard](screenshots/Dashboard.png)

### Backup Timeline

![Backup Timeline](screenshots/Backup-Timeline.png)

### Backup History

![Backup History](screenshots/Recent-Backup-Activity.png)

### Restore History

![Restore History](screenshots/Restore and System-info.png)

### Recent Events

![Recent Events](screenshots/Recent-Events.png)

### Backup Graph

![Backup Graph](screenshots/Backup-Chart.png)

### Docker Running

![Docker](screenshots/Docker-ps.png)

### Backup Execution

![Backup Terminal](screenshots/Backup-Terminal.png)

### Email Notification

![Email Notification](screenshots/Email-Notification.png)

## Author

**Abinaya M**

Aspiring Cloud & DevOps Engineer

GitHub:
https://github.com/abinaya-devops

---

## License

This project is created for learning and portfolio purposes.
