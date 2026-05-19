# Log Analyzer

A Python tool that parses application log files and identifies critical issues.

## Features
- Categorizes logs into INFO, WARNING, and ERROR
- Counts frequency of each error
- Flags recurring errors (3+ occurrences)
- Tracks first and last occurrence timestamp of each error
- Generates a final summary report

## How to Run
python3 analyzer.py

## Why I Built This
In technical support roles, engineers manually scan logs to find root causes.
This tool automates that process — reducing diagnosis time significantly.