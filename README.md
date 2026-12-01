## Project Overview

The Computer Health Monitor is a Python-based project developed as part of my Week 1 Python Internship task at SkillMe.

### 1. Introduction
This project is designed to monitor basic computer storage information using Python. It helps users understand disk usage, folder sizes, and identify the largest files in a selected directory.

### 2. What I Included
- **Disk Usage Monitoring:** Checks the total, used, and free disk space.
- **Folder Size Calculation:** Calculates the total size of the selected folder.
- **Largest Files Identification:** Finds and displays the five largest files.
- **Human-Readable File Sizes:** Converts file sizes from bytes into KB, MB, and GB.
- **Timestamp:** Displays the date and time when the report is generated.
- **Health Log:** Saves a summary of each execution in `health_log.txt`.
- **Error Handling:** Handles invalid folder paths and other file-access errors.

### 3. Tools and Modules Used
- Python
- `os` – To access files and folders.
- `shutil` – To retrieve disk usage information.
- `datetime` – To display the current date and time.

### 4. Project Outcome
Through this project, I learned how to use Python built-in modules, create and use functions, work with files and directories, handle exceptions, and generate reports. I also gained practical experience in applying Python concepts to a real-world task.

### 5. Final Output
When the program runs, it displays a computer storage report containing:
- Total disk space
- Used disk space
- Free disk space
- Selected folder size
- Five largest files
- Report generation date and time

It also creates or updates a `health_log.txt` file to store a summary of the report for future reference.

### 6. Conclusion
This project helped me improve my Python programming skills and understand how automation can be used to monitor basic computer storage information. It was a valuable hands-on learning experience during my Week 1 internship task.
