import re

log_file = "sample_access.log"

with open(log_file, "r", encoding="utf-8") as file:
    logs = file.readlines()

for log in logs:
    
    ip_match = re.search(r'^(\S+)', log)
    
    status_match = re.search(r'" (\d{3}) ', log)

    if ip_match:
        ip = ip_match.group(1)
    else:
        ip = "Unknown"

    if status_match:
        status = status_match.group(1)
    else:
        status = "Unknown"

    print("IP:", ip)
    print("Status:", status)
    print("-" * 30)