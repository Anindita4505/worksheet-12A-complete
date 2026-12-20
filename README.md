# Log File Summary Tool

## 1. What it does

This Python program analyses a log file and displays the five most frequent values in a selected field.

## 2. Why it exists

Log files contain a large amount of information that can be difficult to analyse manually.

This program helps summarise log data, filter lines using a keyword, and identify frequently occurring values.

## 3. Prerequisites

- Python 3
- A log file to analyse
- Terminal or command-line access

## 4. How to run it

Use this command:

```bash
python3 summary.py mylog.txt 6
```

To filter the log using a keyword:

```bash
python3 summary.py mylog.txt 6 wake
```

Here:

- `summary.py` is the Python program.
- `mylog.txt` is the log file.
- `6` is the field position to analyse.
- `wake` is an optional keyword filter.

Change the field position to match the structure of your log file.

## 5. Example output

Run the program on your own log file and paste the actual terminal output here.

Do not use sample numbers as if they were your real results.

## 6. Limitations

- The program expects the selected field to exist in a log line.
- Different operating systems may use different log formats.
- The keyword filter searches for text within a line and does not understand the meaning of the log message.
- The program skips lines that do not contain the selected field.
