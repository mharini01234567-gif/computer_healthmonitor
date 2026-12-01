import os
import shutil
import argparse
from datetime import datetime
from pathlib import Path


def disk_usage(path):
    usage = shutil.disk_usage(path)
    gb = 1024 ** 3
    return usage.total / gb, usage.used / gb, usage.free / gb


def human_size(num_bytes):
    size = float(num_bytes)
    units = ("B", "KB", "MB", "GB", "TB", "PB")

    for unit in units:
        if abs(size) < 1024 or unit == units[-1]:
            return f"{size:.1f} {unit}"
        size /= 1024


def folder_size(path):
    total = 0

    for root, _, files in os.walk(path, followlinks=False):
        for name in files:
            try:
                total += os.path.getsize(os.path.join(root, name))
            except (FileNotFoundError, PermissionError, OSError):
                continue

    return total


def largest_files(path, count=5):
    files = []

    for root, _, names in os.walk(path, followlinks=False):
        for name in names:
            file_path = os.path.join(root, name)
            try:
                size = os.path.getsize(file_path)
            except (FileNotFoundError, PermissionError, OSError):
                continue

            files.append((size, file_path))

    files.sort(key=lambda item: item[0], reverse=True)
    return files[:count]


def append_log(log_path, message):
    with open(log_path, "a", encoding="utf-8") as log_file:
        log_file.write(message + "\n")


def parse_args():
    parser = argparse.ArgumentParser(description="Computer Health Monitor")
    parser.add_argument(
        "folder",
        nargs="?",
        help="Folder to scan (defaults to the current directory)",
    )
    parser.add_argument(
        "--count",
        type=int,
        default=5,
        help="Number of largest files to show",
    )
    parser.add_argument(
        "--log",
        default="health_log.txt",
        help="Log file path",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    if args.count < 1:
        raise SystemExit("Error: --count must be at least 1.")

    folder = args.folder or os.getcwd()
    folder = os.path.abspath(os.path.expanduser(folder))

    if not os.path.isdir(folder):
        raise SystemExit(f"Error: folder does not exist: {folder}")

    now = datetime.now()
    total, used, free = disk_usage(folder)

    used_percent = (used / total) * 100 if total else 0
    free_percent = (free / total) * 100 if total else 0
    total_folder_size = folder_size(folder)
    big_files = largest_files(folder, args.count)

    print("=" * 45)
    print("COMPUTER HEALTH MONITOR")
    print("=" * 45)

    print("\n========== HEALTH REPORT ==========")
    print("Date and Time:", now.strftime("%d-%m-%Y %H:%M:%S"))

    print("\nDISK INFORMATION")
    print(f"Total Space : {total:.2f} GB")
    print(f"Used Space  : {used:.2f} GB")
    print(f"Free Space  : {free:.2f} GB")
    print(f"Used Disk % : {used_percent:.2f}%")
    print(f"Free Disk % : {free_percent:.2f}%")

    print("\nFOLDER INFORMATION")
    print("Scanned Folder:", folder)
    print("Folder Size:", human_size(total_folder_size))

    print(f"\nTOP {args.count} LARGEST FILES")

    if big_files:
        for index, (size, file_path) in enumerate(big_files, start=1):
            print(f"{index}. {file_path} - {human_size(size)}")
    else:
        print("No files found.")

    print("\n===================================")
    print("Health report completed!")

    log_line = (
        f"{now.strftime('%Y-%m-%d %H:%M:%S')} | "
        f"Free Disk: {free_percent:.2f}% | "
        f"Folder Size: {human_size(total_folder_size)}"
    )

    try:
        append_log(args.log, log_line)
        print(f"Summary saved to {args.log}")
    except OSError as error:
        print(f"Could not save summary: {error}")


if __name__ == "__main__":
    main()
