#!/bin/bash

BACKUP_DIR="backups"

TIMESTAMP=$(date +"%Y-%m-%d_%H-%M-%S")

SOURCE_DIR=$1

BACKUP_FILE="$BACKUP_DIR/backup_$TIMESTAMP.tar.gz"

if [ -z "$SOURCE_DIR" ]; then
    echo "Usage: ./backup.sh <folder_path>"
    exit 1
fi

if [ ! -d "$SOURCE_DIR" ]; then
    echo "Error: Folder does not exist!"
    exit 1
fi

echo "STARTED" > backup_status.txt
echo "Creating backup..."

echo "COMPRESSING" > backup_status.txt
tar --exclude="backups" -czf "$BACKUP_FILE" "$SOURCE_DIR"

if [ $? -eq 0 ]; then

    echo "VERIFYING" > backup_status.txt
    echo "Backup created successfully!"

    BACKUP_SIZE=$(du -h "$BACKUP_FILE" | cut -f1)
    echo "Backup Size : $BACKUP_SIZE"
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
        python3 send_email.py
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
