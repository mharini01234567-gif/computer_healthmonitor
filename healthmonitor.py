
import os
import shutil
from datetime import datetime


# 1. Get disk usage information
def disk_usage(path):
    total, used, free = shutil.disk_usage(path)

    gb = 1024 ** 3

    return (
        total / gb,
        used / gb,
        free / gb
    )


# 2. Convert bytes into readable format
def human_size(num_bytes):
    units = ["B", "KB", "MB", "GB", "TB"]

    size = float(num_bytes)

    for unit in units:
        if size < 1024 or unit == "TB":
            return f"{size:.1f} {unit}"

        size /= 1024


# 3. Calculate total folder size
def folder_size(path):
    total_size = 0

    for root, dirs, files in os.walk(path):
        for name in files:
            file_path = os.path.join(root, name)

            try:
                total_size += os.path.getsize(file_path)

            except (PermissionError, OSError):
                continue

    return total_size


# 4. Find the largest files
def largest_files(path, n):
    file_list = []

    for root, dirs, files in os.walk(path):
        for name in files:
            file_path = os.path.join(root, name)

            try:
                size = os.path.getsize(file_path)
                file_list.append((size, file_path))

            except (PermissionError, OSError):
                continue

    file_list.sort(reverse=True)

    return file_list[:n]


# 5. Main program
def main():

    print("=" * 45)
    print("COMPUTER HEALTH MONITOR")
    print("=" * 45)

    folder = input("\nEnter folder path to scan (Press Enter for current folder): ").strip()

    if not folder:
        folder = os.getcwd()

    if not os.path.isdir(folder):
        print("\nError: The folder does not exist!")
        print("Please enter a valid folder path.")
        return

    # Get current timestamp
    now = datetime.now()

    # Get disk information
    total, used, free = disk_usage(folder)

    used_percent = (used / total) * 100
    free_percent = (free / total) * 100

    # Calculate folder size
    total_folder_size = folder_size(folder)

    # Find top 5 largest files
    big_files = largest_files(folder, 5)

    # Display report
    print("\n========== HEALTH REPORT ==========")

    print("Date and Time:", now.strftime("%d-%m-%Y %H:%M:%S"))

    print("\nDISK INFORMATION")
    print(f"Total Space : {total:.2f} GB")
    print(f"Used Space  : {used:.2f} GB")
    print(f"Free Space  : {free:.2f} GB")
    print(f"Free Disk % : {free_percent:.2f}%")

    print("\nFOLDER INFORMATION")
    print("Scanned Folder:", folder)
    print("Folder Size:", human_size(total_folder_size))

    print("\nTOP 5 LARGEST FILES")

    if big_files:
        for index, (size, filepath) in enumerate(big_files, start=1):
            print(
                f"{index}. {filepath} - {human_size(size)}"
            )
    else:
        print("No files found.")

    print("\n===================================")
    print("Health report completed!")

        # 6. Save summary to log file
    log_line = (
        f"{now.strftime('%Y-%m-%d %H:%M:%S')} | "
        f"Free Disk: {free_percent:.2f}% | "
        f"Folder Size: {human_size(total_folder_size)}\n"
    )

    with open("health_log.txt", "a", encoding="utf-8") as log:
        log.write(log_line)

    print("Summary saved to health_log.txt")


if __name__ == "__main__":
    main()
    with open("health_log.txt", "a", encoding="utf-8") as log:
        log.write(log_line)

    print("Summary saved to health_log.txt")
