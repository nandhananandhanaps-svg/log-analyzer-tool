from colorama import Fore, Style, init
from collections import Counter

init(autoreset=True)

ip_list = []

with open("sample.log", "r") as file:
    logs = file.readlines()

print("\n===== COLORED LOG ANALYSIS =====\n")

for line in logs:

    lower = line.lower()

    # Color output
    if "error" in lower:
        print(Fore.RED + line.strip())

    elif "warning" in lower:
        print(Fore.YELLOW + line.strip())

    elif "info" in lower:
        print(Fore.GREEN + line.strip())

    # IP collect
    words = line.split()
    for word in words:
        if word.count(".") == 3:
            ip_list.append(word)

# IP ranking
ip_count = Counter(ip_list)

print("\n===== TOP ATTACKER IPs =====")
for ip, count in ip_count.most_common():
    print(ip, "->", count, "times")
