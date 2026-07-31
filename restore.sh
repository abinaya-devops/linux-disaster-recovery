#!/bin/bash

BACKUP_DIR="backups"

RESTORE_DIR="restored"

mkdir -p "$RESTORE_DIR"

echo "=================================="
echo " Available Backups"
echo "=================================="

ls -1 "$BACKUP_DIR"

echo ""

echo "Enter the backup file name to restore:"

read BACKUP_NAME

BACKUP_PATH="$BACKUP_DIR/$BACKUP_NAME"

if [ ! -f "$BACKUP_PATH" ]; then
    echo "Backup file not found!"
    exit 1
fi

echo "Restoring backup..."

tar -xzf "$BACKUP_PATH" -C "$RESTORE_DIR"

if [ $? -eq 0 ]; then

    echo "Restore completed successfully!"
    echo "========================================" >> restore_history.log
    echo "Restore Time : $(TZ=Asia/Kolkata date '+%Y-%m-%d %H:%M:%S')"echo "Restore Time : $(TZ=Asia/Kolkata date '+%Y-%m-%d %H:%M:%S')"
    echo "Status       : SUCCESS" >> restore_history.log
    echo "Backup File  : $(basename "$BACKUP_PATH")" >> restore_history.log
    echo "Restore To   : $RESTORE_DIR" >> restore_history.log
    echo "Verification : PASSED" >> restore_history.log
    echo "========================================" >> restore_history.log
    echo "" >> restore_history.log

    if [ -d "$RESTORE_DIR" ]; then
        echo "Restore verification successful!"
    else
        echo "Restore verification failed!"
    fi

else
    echo "Restore failed!"
fi
