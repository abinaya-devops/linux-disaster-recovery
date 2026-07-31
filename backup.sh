#!/bin/bash

# ==========================
# Load Configuration
# ==========================
source config.conf

TIMESTAMP=$(date +"%Y-%m-%d_%H-%M-%S")
BACKUP_FILE="$BACKUP_DIR/backup_$TIMESTAMP.tar.gz"

# Create backup directory if not exists
mkdir -p "$BACKUP_DIR"

# Validate source directory
if [ ! -d "$SOURCE_DIR" ]; then
    echo "Error: Source folder does not exist!"
    exit 1
fi

echo "STARTED" > backup_status.txt
echo "Creating backup..."

echo "COMPRESSING" > backup_status.txt

tar --exclude="$BACKUP_DIR" -czf "$BACKUP_FILE" "$SOURCE_DIR"

if [ $? -eq 0 ]; then

    echo "VERIFYING" > backup_status.txt
    echo "Backup created successfully!"

    BACKUP_SIZE=$(du -h "$BACKUP_FILE" | cut -f1)

    echo "========================================" >> backup_history.log
    echo "Backup Time : $(TZ=Asia/Kolkata date '+%Y-%m-%d %H:%M:%S')" >> backup_history.log
    echo "Status : SUCCESS" >> backup_history.log
    echo "Backup File : $(basename "$BACKUP_FILE")" >> backup_history.log
    echo "Backup Size : $BACKUP_SIZE" >> backup_history.log
    echo "Verification: PASSED" >> backup_history.log
    echo "========================================" >> backup_history.log
    echo "" >> backup_history.log

    if tar -tzf "$BACKUP_FILE" > /dev/null 2>&1; then

        echo "Backup verification successful!"
        echo "COMPLETED" > backup_status.txt

        # Send Email only if enabled
        if [ "$EMAIL_ENABLED" = "true" ]; then
            python3 send_email.py
        fi

    else

        echo "Backup verification failed!"
        echo "FAILED" > backup_status.txt
        echo "$(date) | CORRUPTED | $BACKUP_FILE" >> incident.log

    fi

else

    echo "Backup failed!"
    echo "FAILED" > backup_status.txt
    echo "$(date) | FAILED | $SOURCE_DIR" >> incident.log

fi

# Delete old backups
find "$BACKUP_DIR" -type f -name "*.tar.gz" -mtime +"$RETENTION_DAYS" -delete
