import random
import argparse
from datetime import datetime, timedelta

def generate_ip():
    return f"192.168.1.{random.randint(1, 254)}"

def generate_log_line(ip, timestamp, endpoint, status):
    return f'{timestamp} - {ip} - "{endpoint}" - {status}\n'

def generate_logs(minutes=10, bruteforce_ip=None, scan_ip=None, ddos_ip=None):
    start = datetime.now()
    logs = []

    for i in range(minutes * 60):
        t = start + timedelta(seconds=i)

        # Normal traffic
        ip = generate_ip()
        endpoint = random.choice(["/home", "/login", "/profile", "/dashboard"])
        status = random.choice([200, 200, 200, 404, 401])
        logs.append(generate_log_line(ip, t, endpoint, status))

        # Bruteforce
        if bruteforce_ip and i % 5 == 0:
            logs.append(generate_log_line(bruteforce_ip, t, "/login", 401))

        # Scan
        if scan_ip and i % 4 == 0:
            endpoint = f"/page_{random.randint(1, 60)}"
            logs.append(generate_log_line(scan_ip, t, endpoint, 200))

        # DDoS
        if ddos_ip and i % 1 == 0:
            for _ in range(5):
                logs.append(generate_log_line(ddos_ip, t, "/home", 200))

    return logs


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    parser.add_argument("--minutes", type=int, default=5)
    parser.add_argument("--bruteforce")
    parser.add_argument("--scan")
    parser.add_argument("--ddos")
    args = parser.parse_args()

    logs = generate_logs(args.minutes, args.bruteforce, args.scan, args.ddos)

    with open(args.out, "w") as f:
        f.writelines(logs)

    print(f"Generated logs saved to {args.out}")
