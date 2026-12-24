import re

with open("04-ioc-extractor/report.txt") as report_file: text = report_file.read()

ips = re.findall(r"\d+\.\d+\.\d+\.\d+", text)
unique_ips = set(ips)
print(unique_ips)
