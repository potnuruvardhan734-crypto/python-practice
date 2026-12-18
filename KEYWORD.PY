keywords = ["ERROR", "WARNING", "FAILED LOGIN"]

counts = {
    "ERROR": 0,
    "WARNING": 0,
    "FAILED LOGIN": 0
}

try:
    with open("server.log") as f:
        for line in f:
            for k in keywords:
                if k in line.upper():
                    counts[k] += 1

except FileNotFoundError:
    print("server.log not found")
    raise SystemExit

for k, n in counts.items():
    print(f"{k:<14}: {n}")

if counts["FAILED LOGIN"] >= 3:
    print("ALERT: possible brute-force attack")
