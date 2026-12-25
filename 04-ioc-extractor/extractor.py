import re

with open("04-ioc-extractor/report.txt") as report_file: text = report_file.read()

ips = re.findall(r"\d+\.\d+\.\d+\.\d+", text)
unique_ips = set(ips)
print(unique_ips)

emails = set(re.findall(r"[\w.]+@[\w.]+", text))
print(emails)

urls = set()
for url in re.findall(r"https?://\S+", text):
    urls.add(url.rstrip("."))
print(urls)

hashes = set(re.findall(r"[a-f0-9]{64}", text))
print(hashes)
