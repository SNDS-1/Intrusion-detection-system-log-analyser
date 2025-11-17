from datetime import datetime

def parse_log_line(line):
    try:
        parts = line.strip().split(" - ")

        timestamp = datetime.fromisoformat(parts[0])
        ip = parts[1]
        endpoint = parts[2].strip('"')
        status = int(parts[3])

        return {
            "timestamp": timestamp,
            "ip": ip,
            "endpoint": endpoint,
            "status": status
        }
    except:
        return None


def parse_log_file(path):
    events = []

    with open(path, "r") as f:
        for line in f:
            event = parse_log_line(line)
            if event:
                events.append(event)

    return events
