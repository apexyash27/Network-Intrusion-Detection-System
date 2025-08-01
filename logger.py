from datetime import datetime

LOG_FILE = "ids.log"

def log_intrusion(type_, ip, ports, duration):
    now = datetime.now().strftime("%d-%m-%y %H:%M:%S")
    log_line = f"{now} — {type_} — {ip} — {','.join(map(str, ports))} — {duration}"
    with open(LOG_FILE, "a") as f:
        f.write(log_line + "\n")
    print("ALERT:", log_line)

def display_logs():
    try:
        with open(LOG_FILE, "r") as f:
            print("\n--- IDS Logs ---")
            print(f.read())
    except FileNotFoundError:
        print("No logs found.")
