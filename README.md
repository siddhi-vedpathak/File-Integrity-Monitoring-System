# File Integrity Monitoring System
A Python-based File Integrity Monitoring System that monitors files using SHA-256 hashing and detects unauthorized file changes.
## Features
- SHA-256 file hashing
- New file detection
- File modification detection
- File deletion detection
- Risk-level alerts
- Activity logging with timestamps
- Live activity visualization using Matplotlib

## Technologies Used
- Python
- SHA-256 (Hashlib)
- Matplotlib
- JSON
- File Handling

## Project Structure
text
file_integrity_monitoring_system/
│
├── main.py
├── requirements.txt
├── .gitignore
└── testfiles/

## Installation
1. Clone this repository:
bash
git clone YOUR_GITHUB_REPOSITORY_URL
2. Open the project folder:
bash
cd file_integrity_monitoring_system
3. Install dependencies:
bash
pip install -r requirements.txt

## How to Run
bash
python main.py
The system creates an initial baseline of the files inside the `testfiles` folder and checks for changes every 10 seconds.

## Detection Types

| Event | Risk Level |
|---|---|
| New File | Low |
| Modified File | Medium |
| Deleted File | High |

## Output
Detected file activities are displayed as terminal alerts, recorded in `log.txt`, and visualized through a bar chart.

## Note
This project is a demonstration of file integrity monitoring. It monitors the specified folder while the program is running.
