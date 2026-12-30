from collections import Counter

failed_ips = Counter()
success_events = []

with open("sample_auth.log", "r", encoding="utf-8", errors="ignore") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        parts = line.split()
        event = next((p for p in parts if "LOGIN" in p), "UNKNOWN")
        ip = next((p.split("=", 1)[1] for p in parts if p.startswith("ip=")), "NO_IP")

        if event == "FAILED_LOGIN":
            failed_ips[ip] += 1
        elif event == "SUCCESS_LOGIN":
            success_events.append(line)

print("=== Top IPs con intentos fallidos ===")
for ip, count in failed_ips.most_common():
    print(f"{ip}: {count}")

print("\n=== Accesos exitosos (prioridad de revisión) ===")
for ev in success_events:
    print(ev)