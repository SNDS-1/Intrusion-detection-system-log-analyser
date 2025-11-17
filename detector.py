import json
from colorama import Fore, Style
from datetime import timedelta

from utils import save_alert


def load_rules():
    with open("rules.json", "r") as f:
        return json.load(f)


def detect_anomalies(features):
    rules = load_rules()
    alerts = []

    for ip, f in features.items():

        # --- RULE 1 : Bruteforce ---
        if f["failed_logins"] >= rules["bruteforce"]["failed_logins_threshold"]:
            msg = f"[BRUTEFORCE] {ip} has {f['failed_logins']} failed logins"
            print(Fore.RED + msg + Style.RESET_ALL)
            alerts.append(msg)
            save_alert(msg)

        # --- RULE 2 : Scan ---
        # Scan rule: alert only if IP accesses many different 404 endpoints
        if len(f.get("not_found_endpoints", [])) >= rules["scan"]["unique_endpoints_threshold"]:
            msg = f"[SCAN] {ip} accessed {len(f['not_found_endpoints'])} different missing pages"
            print(Fore.YELLOW + msg + Style.RESET_ALL)
            alerts.append(msg)
            save_alert(msg)

        # --- RULE 3 : DDoS ---
        timestamps = sorted(f["timestamps"])
        if len(timestamps) > 1:
            window = timedelta(seconds=1)
            count = sum(1 for i in range(1, len(timestamps))
                        if timestamps[i] - timestamps[i-1] <= window)

            if count >= rules["ddos"]["max_rate_threshold"]:
                msg = f"[DDoS] {ip} sent {count} requests in 1 second"
                print(Fore.MAGENTA + msg + Style.RESET_ALL)
                alerts.append(msg)
                save_alert(msg)

    return alerts
