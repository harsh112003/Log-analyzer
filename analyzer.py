# Step 1: Open and read the log file
with open("app.log", "r") as f:
    lines = f.readlines()

# Step 2: Create empty lists for each log level
info_logs = []
warning_logs = []
error_logs = []

# Step 3: Loop through each line and sort them
for line in lines:
    if "INFO" in line:
        info_logs.append(line.strip())
    elif "WARNING" in line:
        warning_logs.append(line.strip())
    elif "ERROR" in line:
        error_logs.append(line.strip())

# Step 4: Print a basic summary
print("===== LOG SUMMARY =====")
print(f"Total INFO logs:    {len(info_logs)}")
print(f"Total WARNING logs: {len(warning_logs)}")
print(f"Total ERROR logs:   {len(error_logs)}")

# Step 5: Count frequency of each error
error_frequency = {}

for error in error_logs:
    # Extract just the error message part after the log level
    message = error.split("ERROR")[1].strip()
    
    if message in error_frequency:
        error_frequency[message] += 1
    else:
        error_frequency[message] = 1

# Step 6: Print error frequency
print("\n===== ERROR FREQUENCY =====")
for message, count in error_frequency.items():
    print(f"  [{count} times] {message}")

# Step 7: Flag recurring errors (3 or more times)
print("\n===== RECURRING ERRORS (3+ times) =====")
recurring_found = False
for message, count in error_frequency.items():
    if count >= 3:
        print(f"  ⚠️  CRITICAL: '{message}' occurred {count} times!")
        recurring_found = True

if not recurring_found:
    print("  No recurring errors found.")



    # Step 8: Find first and last occurrence of each error
print("\n===== ERROR TIMELINE =====")

error_timeline = {}

for error in error_logs:
    timestamp = error.split(" ")[0] + " " + error.split(" ")[1]
    message = error.split("ERROR")[1].strip()
    
    if message not in error_timeline:
        error_timeline[message] = {"first": timestamp, "last": timestamp}
    else:
        error_timeline[message]["last"] = timestamp

for message, times in error_timeline.items():
    print(f"\n  Error   : {message}")
    print(f"  First   : {times['first']}")
    print(f"  Last    : {times['last']}")

# Step 9: Final summary line
print("\n===== FINAL REPORT =====")
print(f"  Total lines scanned : {len(lines)}")
print(f"  Unique errors found : {len(error_frequency)}")
print(f"  Recurring errors    : {sum(1 for c in error_frequency.values() if c >= 3)}")
print("\n  Log analysis complete. ✅")
