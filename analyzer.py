from colorama import Fore, Style, init
from collections import Counter

init(autoreset=True)

ip_list = []
error_count = 0
warning_count = 0
failed_login = 0

with open("sample.log", "r") as file:
    logs = file.readlines()

print("\n===== LIVE SECURITY ANALYSIS =====\n")

for line in logs:

    lower = line.lower()

    # ERROR
    if "error" in lower:
        error_count += 1
        print(Fore.RED + line.strip())

    # WARNING
    elif "warning" in lower:
        warning_count += 1
        print(Fore.YELLOW + line.strip())

    # INFO
    elif "info" in lower:
        print(Fore.GREEN + line.strip())

    # Failed login
    if "failed" in lower:
        failed_login += 1

    # IP extract
    words = line.split()
    for word in words:
        if word.count(".") == 3:
            ip_list.append(word)

# IP ranking
ip_count = Counter(ip_list)

# ALERT LEVEL
alert = "LOW"

if failed_login >= 5:
    alert = "HIGH 🚨"
elif failed_login >= 2:
    alert = "MEDIUM ⚠️"

print("\n===== SECURITY SUMMARY =====")
print("Errors:", error_count)
print("Warnings:", warning_count)
print("Failed Logins:", failed_login)
print("Alert Level:", alert)

print("\n===== TOP ATTACKER IPs =====")
for ip, count in ip_count.most_common():
    print(ip, "->", count, "times")

# REPORT FILE
with open("final_report.txt", "w", encoding="utf-8") as report:
    report.write("SECURITY REPORT\n\n")
    report.write(f"Errors: {error_count}\n")
    report.write(f"Warnings: {warning_count}\n")
    report.write(f"Failed Logins: {failed_login}\n")
    report.write(f"Alert Level: {alert}\n\n")

    report.write("Top IPs:\n")
    for ip, count in ip_count.most_common():
        report.write(f"{ip} -> {count} times\n")