# File Integrity Monitoring System
This is a Python-based project that monitors files and detects changes using SHA-256 hashing. It helps identify when a file is added, modified, or deleted from the monitored folder.

## Features
- SHA-256 file hashing
- Detection of new files
- Detection of modified files
- Detection of deleted files
- Risk-level alerts
- Activity logging with timestamps
- Live activity visualization using Matplotlib

## Technologies Used
- Python
- Hashlib (SHA-256)
- Matplotlib
- JSON
- File Handling

## Project Structure
```text
file_integrity_monitoring_system/
│
├── main.py
├── requirements.txt
├── .gitignore
└── testfiles/
    └── sample.txt
```
## Installation

1. Clone this repository:
```bash
git clone https://github.com/siddhi-vedpathak/File-Integrity-Monitoring-System.git
```
2. Open the project folder:
```bash
cd File-Integrity-Monitoring-System
```
3. Install the required libraries:
```bash
pip install -r requirements.txt
```
## How to Run
Run the following command:

```bash
python main.py
```
The system creates an initial baseline of the files inside the `testfiles` folder. It then checks the folder for changes every 10 seconds.

## Detection Types
| Event | Risk Level |
|---|---|
| New File | Low |
| Modified File | Medium |
| Deleted File | High |

## Output
When any file change is detected, an alert is displayed in the terminal. The activity is also saved in `log.txt` with a timestamp and shown in a bar chart.

## Note
This project is developed for learning and demonstration purposes. It monitors the specified folder only while the program is running.
