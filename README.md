## Log File Error Archiver
A Python project that reads server logs, detects important messages, and saves matching entries in a separate archive file.
## Features
- Detects ERROR, CRITICAL, and WARNING entries.
- Archives matching entries in error_archive.log.
- Prevents duplicate entries.
- Filters log entries by date.
- Monitors newly added log entries.
- Generates a summary report.
## Requirements
- Python 3.x
- No external libraries required.
## Project Files
```text
Log_File_Error_Archiver/
├── main.py
├── server.log
├── error_archive.log
├── error_report.txt
└── README.md
```text 
---
## How to Run
Keep main.py and server.log in the same folder.
Open the folder in VS Code or a terminal.
Run:
python main.py
## Choose an option from the menu:
1 -- Process the complete log file.
2 -- Filter entries by date.
3 -- Monitor new log entries.
4 -- Exit.
For the sample server.log, use 2026-11-14 as both dates when testing option 2.

---

## Output

- error_archive.log -- stores detected entries.
- error_report.txt -- contains the summary of archived entries.
The sample log contains 5 matching entries: 2 ERROR, 1 CRITICAL, and 2 WARNING.
## Technologies
Python, file handling, functions, lists, sets, dictionaries, exception handling, and date/time processing.
