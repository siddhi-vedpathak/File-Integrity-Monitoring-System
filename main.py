
import hashlib
import os
import json
import time
import datetime
import matplotlib.pyplot as plt

# Project folder
PROJECT_FOLDER = os.path.dirname(os.path.abspath(__file__))

# Folder to monitor
MONITOR_FOLDER = os.path.join(PROJECT_FOLDER, "testfiles")

BASELINE_FILE = os.path.join(PROJECT_FOLDER, "baseline.json")
LOG_FILE = os.path.join(PROJECT_FOLDER, "log.txt")

# Activity counters
added_count = 0
modified_count = 0
deleted_count = 0

print("========================================")
print("   FILE INTEGRITY MONITORING SYSTEM")
print("========================================")


# Calculate SHA-256 hash
def calculate_hash(filepath):

    sha256 = hashlib.sha256()

    try:
        with open(filepath, "rb") as f:

            while True:

                chunk = f.read(4096)

                if not chunk:
                    break

                sha256.update(chunk)

        return sha256.hexdigest()

    except OSError:
        return None


# Show file change alert
def show_alert(message, filepath, risk, event_type):

    global added_count, modified_count, deleted_count

    current_time = datetime.datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    print("\n[ALERT]", message)
    print("File Name :", filepath)
    print("Risk Level:", risk)
    print("Time      :", current_time)

    with open(LOG_FILE, "a", encoding="utf-8") as log:

        log.write(
            f"{message} - {filepath} - {current_time}\n"
        )

    if event_type == "added":
        added_count += 1

    elif event_type == "modified":
        modified_count += 1

    elif event_type == "deleted":
        deleted_count += 1


# Scan folder and calculate file hashes
def scan_folder(folder_path):

    current_files = {}

    for root, dirs, files in os.walk(folder_path):

        # Ignore unnecessary folders
        dirs[:] = [
            d for d in dirs
            if d not in [".venv", "__pycache__"]
        ]

        for file in files:

            path = os.path.join(root, file)

            file_hash = calculate_hash(path)

            if file_hash:

                relative_path = os.path.relpath(
                    path, folder_path
                )

                current_files[relative_path] = file_hash

    return current_files


# Create initial baseline
def create_baseline(folder_path):

    baseline = scan_folder(folder_path)

    with open(BASELINE_FILE, "w", encoding="utf-8") as f:

        json.dump(baseline, f, indent=4)

    print("\n[INFO] Baseline created successfully!")
    print("[INFO] Files recorded:", len(baseline))

    return baseline


# Display activity chart
def show_bar_chart():

    labels = ["Added", "Modified", "Deleted"]

    sizes = [
        added_count,
        modified_count,
        deleted_count
    ]

    plt.clf()

    bars = plt.bar(
        labels,
        sizes,
        color=["green", "orange", "red"]
    )

    plt.title("File Integrity Monitoring Activity")
    plt.ylabel("Number of files")

    for bar, size in zip(bars, sizes):

        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.1,
            str(size),
            ha="center",
            va="bottom"
        )

    plt.ylim(0, max(sizes + [1]) + 1)

    plt.pause(0.1)


# Monitor folder continuously
def monitor_files(folder_path, previous_files):

    print("\n[INFO] Monitoring Started...")
    print("[INFO] Checking every 10 seconds.")
    print("[INFO] Press Ctrl + C to stop.\n")

    plt.ion()
    plt.figure("File Monitoring Activity")

    try:

        while True:

            current_files = scan_folder(folder_path)

            # Detect deleted files
            for path in previous_files:

                if path not in current_files:

                    show_alert(
                        "FILE DELETED",
                        path,
                        "HIGH",
                        "deleted"
                    )

            # Detect modified files
            for path in previous_files:

                if path in current_files:

                    if previous_files[path] != current_files[path]:

                        show_alert(
                            "FILE MODIFIED",
                            path,
                            "MEDIUM",
                            "modified"
                        )

            # Detect new files
            for path in current_files:

                if path not in previous_files:

                    show_alert(
                        "NEW FILE DETECTED",
                        path,
                        "LOW",
                        "added"
                    )

            # Update previous file records
            previous_files = current_files.copy()

            # Update graph
            show_bar_chart()

            time.sleep(10)

    except KeyboardInterrupt:

        print("\n[INFO] Monitoring stopped by user.")

    finally:

        plt.ioff()
        plt.close("all")


# Main program
if __name__ == "__main__":

    os.makedirs(MONITOR_FOLDER, exist_ok=True)

    initial_baseline = create_baseline(MONITOR_FOLDER)

    monitor_files(MONITOR_FOLDER, initial_baseline)
