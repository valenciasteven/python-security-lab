import re

with open("04-ioc-extractor/report.txt") as report_file: text = report_file.read()

ips = re.findall(r"\d+\.\d+\.\d+\.\d+", text)
unique_ips = set(ips)

emails = set(re.findall(r"[\w.]+@[\w.]+", text))

urls = set()
for url in re.findall(r"https?://\S+", text):
    urls.add(url.rstrip("."))

hashes = set(re.findall(r"[a-f0-9]{64}", text))

iocs = {
    "IP addresses": unique_ips,
    "Emails": emails,
    "URLs": urls,
    "SHA256 hashes": hashes,
}

for ioc_type, items in iocs.items():
    print(f"== {ioc_type} ({len(items)}) ==")
    for item in sorted(items):
        print(f" {item}")