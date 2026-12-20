failed_counts = {}                                   # NEW

with open("03-log-analyzer/auth.log") as log_file:
    for line in log_file:
        if "Failed password" in line:
            words = line.split()
            from_position = words.index("from")
            ip = words[from_position + 1]

            if ip in failed_counts:                  # NEW
                failed_counts[ip] += 1               # NEW
            else:                                    # NEW
                failed_counts[ip] = 1                # NEW

THRESHOLD = 3
print("Failed SSH logins by IP")
print("-" * 35)

for ip, count in failed_counts.items():
    if count >= THRESHOLD:
        print(f"[ALERT] {ip}: {count} failed attempts")
    else:
        print(f" {ip}: {count} failed attempts")