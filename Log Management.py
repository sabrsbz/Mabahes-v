
from collections import defaultdict


def read_logs(filename):
    logs = []

    with open(filename, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):

            line = line.strip()

            if not line:
                continue

            parts = line.split("/", 3)

            if len(parts) != 4:
                raise ValueError(
                    f"Invalid log format in line {line_number}"
                )

            date, time, log_type, message = parts

            log_type = log_type.upper()

            if log_type not in ["ERROR", "INFO", "WARNING"]:
                print(f"Warning: Unknown log type '{log_type}'")
                raise ValueError(
                    f"Invalid log type in line {line_number}"
                )

            logs.append({
                "date": date,
                "time": time,
                "type": log_type,
                "message": message
            })

    return logs


# Save all errors in Error.log
def save_errors(logs):
    with open("Error.log", "w", encoding="utf-8") as file:

        for log in logs:
            if log["type"] == "ERROR":
                file.write(
                    f'{log["date"]}/{log["time"]}/'
                    f'{log["type"]}/{log["message"]}\n'
                )

    print("Errors saved in Error.log")


# Count logs by type on a specific date
def count_logs_by_date(logs, selected_date):

    counts = {
        "ERROR": 0,
        "INFO": 0,
        "WARNING": 0
    }

    for log in logs:
        if log["date"] == selected_date:
            counts[log["type"]] += 1

    print(f"\nLog statistics for {selected_date}:")

    for log_type, count in counts.items():
        print(f"{log_type}: {count}")


# Find the day with the most errors
def most_error_day(logs):

    error_counts = defaultdict(int)

    for log in logs:
        if log["type"] == "ERROR":
            error_counts[log["date"]] += 1

    if not error_counts:
        print("No errors found!")
        return

    max_errors = max(error_counts.values())

    print("\nDay(s) with the most errors:")

    for date, count in error_counts.items():
        if count == max_errors:
            print(f"{date}: {count} errors")


# Main program
try:
    logs = read_logs("log.txt")

    save_errors(logs)

    selected_date = input(
        "\nEnter date (Example: 2026-11-9): "
    )

    count_logs_by_date(logs, selected_date)

    most_error_day(logs)

except FileNotFoundError:
    print("Log file not found!")

except ValueError as error:
    print("Log Error:", error)
