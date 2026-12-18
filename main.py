import os
import time
from datetime import datetime

LOG_FILE = "server.log"
ARCHIVE_FILE = "error_archive.log"
REPORT_FILE = "error_report.txt"
ERROR_LEVELS = ["ERROR", "CRITICAL", "WARNING"]


def read_log_file():
    try:
        print("Reading file:", os.path.abspath(LOG_FILE))
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            lines = file.readlines()
        print("Total log lines:", len(lines))
        return lines
    except FileNotFoundError:
        print("Error: server.log was not found. Keep it in the same folder as main.py.")
        return []


def detect_errors(lines):
    return [
        line for line in lines
        if any(level in line.upper() for level in ERROR_LEVELS)
    ]


def get_existing_entries():
    if not os.path.exists(ARCHIVE_FILE):
        return set()
    with open(ARCHIVE_FILE, "r", encoding="utf-8") as file:
        return set(line.strip() for line in file)


def archive_errors(errors):
    existing = get_existing_entries()
    new_errors = []

    for error in errors:
        clean_error = error.strip()
        if clean_error and clean_error not in existing:
            new_errors.append(error if error.endswith("\n") else error + "\n")
            existing.add(clean_error)

    if new_errors:
        with open(ARCHIVE_FILE, "a", encoding="utf-8") as file:
            file.writelines(new_errors)

    print(len(new_errors), "new entries archived.")
    return new_errors


def count_errors(errors):
    counts = {"ERROR": 0, "CRITICAL": 0, "WARNING": 0}
    for line in errors:
        upper_line = line.upper()
        for level in ("CRITICAL", "ERROR", "WARNING"):
            if level in upper_line:
                counts[level] += 1
                break
    return counts


def filter_by_date(errors, start_date, end_date):
    filtered = []
    for line in errors:
        try:
            log_date = datetime.strptime(line[:19], "%Y-%m-%d %H:%M:%S")
            if start_date <= log_date <= end_date:
                filtered.append(line)
        except ValueError:
            continue
    return filtered


def generate_report(counts, total):
    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write("LOG FILE ERROR ARCHIVER REPORT\n")
        file.write("=" * 35 + "\n")
        file.write("Report generated: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n\n")
        file.write("Total newly archived entries: " + str(total) + "\n")
        file.write("ERROR entries: " + str(counts["ERROR"]) + "\n")
        file.write("CRITICAL entries: " + str(counts["CRITICAL"]) + "\n")
        file.write("WARNING entries: " + str(counts["WARNING"]) + "\n")
    print("Report generated successfully!")


def process_log():
    print("\nReading server log file...\n")
    lines = read_log_file()
    if not lines:
        print("No log entries found.")
        return

    errors = detect_errors(lines)
    print("Total matching entries found:", len(errors))
    new_errors = archive_errors(errors)
    counts = count_errors(new_errors)

    print("\nNewly archived entries by category:")
    print("ERROR entries:", counts["ERROR"])
    print("CRITICAL entries:", counts["CRITICAL"])
    print("WARNING entries:", counts["WARNING"])
    generate_report(counts, len(new_errors))
    print("\nLog processing completed!")


def process_date_range():
    try:
        start = datetime.strptime(input("Enter start date (YYYY-MM-DD): ").strip(), "%Y-%m-%d")
        end = datetime.strptime(input("Enter end date (YYYY-MM-DD): ").strip(), "%Y-%m-%d")
        end = end.replace(hour=23, minute=59, second=59)

        if start > end:
            print("Start date cannot be after end date.")
            return

        lines = read_log_file()
        errors = detect_errors(lines)
        print("Detected error entries:", len(errors))
        filtered = filter_by_date(errors, start, end)
        print("\nMatching entries:", len(filtered))

        new_errors = archive_errors(filtered)
        counts = count_errors(new_errors)
        print("ERROR entries:", counts["ERROR"])
        print("CRITICAL entries:", counts["CRITICAL"])
        print("WARNING entries:", counts["WARNING"])
        generate_report(counts, len(new_errors))
    except ValueError:
        print("Invalid date. Please use YYYY-MM-DD.")


def monitor_log():
    print("\nMonitoring server log file...")
    print("Append new lines to server.log to test this feature.")
    print("Press Ctrl+C to stop monitoring.\n")

    if not os.path.exists(LOG_FILE):
        print("Server log file not found!")
        return

    try:
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            file.seek(0, os.SEEK_END)
            while True:
                line = file.readline()
                if not line:
                    time.sleep(2)
                    continue
                errors = detect_errors([line])
                if errors:
                    new_errors = archive_errors(errors)
                    if new_errors:
                        print("New entry archived:", line.strip())
    except KeyboardInterrupt:
        print("\nMonitoring stopped.")


def main():
    while True:
        print("\n================================")
        print("     LOG FILE ERROR ARCHIVER")
        print("================================")
        print("1. Process server log file")
        print("2. Filter errors by date")
        print("3. Monitor log file automatically")
        print("4. Exit")
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            process_log()
        elif choice == "2":
            process_date_range()
        elif choice == "3":
            monitor_log()
        elif choice == "4":
            print("Thank you for using Log File Error Archiver!")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
