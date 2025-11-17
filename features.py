from collections import defaultdict

def extract_features(events):
    data = defaultdict(lambda: {
        "total_requests": 0,
        "failed_logins": 0,
        "unique_endpoints": set(),
        "timestamps": [],
        "not_found_endpoints": set()
    })

    for e in events:
        ip = e["ip"]
        data[ip]["total_requests"] += 1
        data[ip]["timestamps"].append(e["timestamp"])
        data[ip]["unique_endpoints"].add(e["endpoint"])

        if e["status"] == 401:
            data[ip]["failed_logins"] += 1

        if e["status"] == 404:
            data[ip]["not_found_endpoints"].add(e["endpoint"])

    return data
