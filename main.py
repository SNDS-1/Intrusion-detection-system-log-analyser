import argparse
from parser import parse_log_file
from features import extract_features
from detector import detect_anomalies

def main():
    parser = argparse.ArgumentParser(description="Simple IDS Log Analyzer")
    parser.add_argument("--log", required=True, help="Path to log file")
    args = parser.parse_args()

    print("📄 Parsing logs...")
    events = parse_log_file(args.log)

    print(f"✔ Loaded {len(events)} events")

    print("\n🔍 Extracting features...")
    features = extract_features(events)

    print("🚨 Detecting anomalies...\n")
    alerts = detect_anomalies(features)

    print("\n===== SUMMARY =====")
    if alerts:
        for a in alerts:
            print("•", a)
    else:
        print("No anomalies detected.")


if __name__ == "__main__":
    main()
