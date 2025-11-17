import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from parser import parse_log_file
from detector import detect_anomalies
from utils import save_alert

# Création de la fenêtre principale
root = tk.Tk()
root.title("IDS Log Analyzer")
root.geometry("700x500")

# Tableau pour les alertes
tree = ttk.Treeview(root, columns=("IP", "Type", "Message"))
tree.heading("#0", text="Time")
tree.heading("IP", text="IP")
tree.heading("Type", text="Attack Type")
tree.heading("Message", text="Details")
tree.column("#0", width=150)
tree.column("IP", width=120)
tree.column("Type", width=100)
tree.column("Message", width=300)
tree.pack(fill="both", expand=True, padx=10, pady=10)

# Fonction pour analyser et afficher les logs
def load_and_analyze_log():
    file_path = filedialog.askopenfilename(title="Select a log file", filetypes=[("Log files", "*.log"), ("All files", "*.*")])
    if not file_path:
        return

    try:
        events = parse_log_file(file_path)
        if not events:
            messagebox.showinfo("Info", "No valid events found in the log.")
            return

        # Construire les features par IP
        features = {}
        for event in events:
            ip = event["ip"]
            if ip not in features:
                features[ip] = {"failed_logins": 0, "unique_endpoints": set(), "timestamps": []}

            # Compter login échoués
            if event["status"] >= 400:
                features[ip]["failed_logins"] += 1

            features[ip]["unique_endpoints"].add(event["endpoint"])
            features[ip]["timestamps"].append(event["timestamp"])

        # Détection
        alerts = detect_anomalies(features)

        # Affichage dans le tableau
        for alert in alerts:
            tree.insert("", "end", text="", values=(alert.split()[1], alert.split("]")[0][1:], alert))

        messagebox.showinfo("Done", f"{len(alerts)} alerts detected!")

    except Exception as e:
        messagebox.showerror("Error", f"Error processing log: {str(e)}")

# Bouton pour charger et analyser un log
tk.Button(root, text="Load & Analyze Log", command=load_and_analyze_log, width=25).pack(pady=10)

# Bouton pour effacer le tableau
def clear_table():
    for item in tree.get_children():
        tree.delete(item)

tk.Button(root, text="Clear Alerts", command=clear_table, width=25).pack(pady=5)

# Démarrage de la GUI
root.mainloop()
