# IOC Extractor

Pulls indicators of compromise (IP addresses, emails, URLs and SHA256 hashes) out of a text report, removes duplicates and prints them grouped by type.

## Run it
From the repo's main folder:
```
python3 04-ioc-extractor/extractor.py
```

## Example output
```
== IP addresses (2) ==
  198.51.100.23
  203.0.113.45
== Emails (1) ==
  billing@invoices.example
== URLs (1) ==
  http://login.secure.example/verify
== SHA256 hashes (1) ==
  e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

## How it works
Each IOC type has a regular expression describing what it looks like. `re.findall()` finds every match, a set removes duplicates, and trailing punctuation is trimmed from URLs.

## Sample data
`report.txt` is made up. It uses reserved example IPs and `.example` domains.

## Python concepts practiced
Regular expressions (`re`), sets, `.rstrip()`, nested loops, `sorted()`