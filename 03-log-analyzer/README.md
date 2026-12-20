# SSH Log Analyzer

Reads a Linux SSH auth log, counts failed login attempts per IP address, and flags IPs that reach a threshold as possible brute-force attacks.

## Run it
From the repo's main folder:
```
python3 03-log-analyzer/analyzer.py
```

## Example output
```
Failed SSH logins by IP
-----------------------------------
[ALERT] 203.0.113.45: 4 failed attempts
        198.51.100.7: 2 failed attempts
```

## How it works
1. Opens `auth.log` and reads it one line at a time
2. Keeps only lines containing "Failed password"
3. Splits each line into words and takes the IP that follows "from"
4. Tallies failures per IP in a dictionary
5. Flags any IP with 3 or more failures (the `THRESHOLD` setting)

## Sample data
`auth.log` is made up. Its IPs come from ranges reserved for documentation, so there is no real data in it.

## Python concepts practiced
Reading files with `open()`, `for` loops, `.strip()`, `.split()`, list positions and `.index()`, dictionaries as counters, thresholds with `if/else`