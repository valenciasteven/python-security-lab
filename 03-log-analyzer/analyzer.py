with open("03-log-analyzer/auth.log") as log_file:
    for line in log_file:
        if "Failed password" in line:
            print(line.strip())
        