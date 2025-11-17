import os

def save_alert(message):
    os.makedirs("data", exist_ok=True)
    with open("data/alerts.log", "a") as f:
        f.write(message + "\n")
