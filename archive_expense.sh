#!/bin/bash

EXPENSE_DIR="expenses"
ARCHIVE_DIR="archives"
LOG_FILE="archive_log.txt"

# 1. Check if archives directory exists; if not, create it
if [ ! -d "$ARCHIVE_DIR" ]; then
    mkdir "$ARCHIVE_DIR"
fi

move_to_archive() {
    FILE_TO_ARCHIVE="$1"

    if [ -f "$EXPENSE_DIR/$FILE_TO_ARCHIVE" ]; then
        mv "$EXPENSE_DIR/$FILE_TO_ARCHIVE" "$ARCHIVE_DIR/"
        echo "$(date '+%Y-%m-%d %H:%M:%S') - Archived file: $FILE_TO_ARCHIVE" >> "$LOG_FILE"
        echo "File '$FILE_TO_ARCHIVE' has been archived."
    else
        echo "Error: File '$FILE_TO_ARCHIVE' not found in expenses directory."
    fi
}


search_archive() {
    SEARCH_DATE="$1"
    FILE_NAME="expenses_${SEARCH_DATE}.txt"

    if [ -f "$ARCHIVE_DIR/$FILE_NAME" ]; then
        echo "Found in archive:"
        echo "----------------------------------------"
        cat "$ARCHIVE_DIR/$FILE_NAME"
        echo "----------------------------------------"
    else
        echo "No archived file found for date $SEARCH_DATE."
    fi
}

echo "======================================="
echo "      EXPENSE ARCHIVING SYSTEM"
echo "======================================="
echo "1. Archive an expense file"
echo "2. Search archived file by date (YYYY-MM-DD)"
echo "3. Exit"
echo "======================================="
read -p "Choose an option (1-3): " OPTION

case $OPTION in
    1)
        read -p "Enter exact filename to archive (e.g., expenses_2025-11-07.txt): " FILE_NAME
        move_to_archive "$FILE_NAME"
        ;;
    2)
        read -p "Enter date (YYYY-MM-DD) to search: " DATE_SEARCH
        search_archive "$DATE_SEARCH"
        ;;
    3)
        echo "Exiting..."
        exit 0
        ;;
    *)
        echo "Invalid option."
        ;;
esac
