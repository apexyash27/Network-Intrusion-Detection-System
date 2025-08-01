from monitor import start_sniffing, stop_sniffing
from prevention import show_blocked_ips, clear_blocked_ips, unblock_ip
from logger import display_logs
import threading

running = False
sniffer_thread = None

def cli():
    global running, sniffer_thread
    while True:
        print("\n--- NIDPS CLI ---")
        print("1. Start IDS")
        print("2. Stop IDS")
        print("3. View Live Traffic")
        print("4. View Intrusion Logs")
        print("5. Display Blocked IPs")
        print("6. Clear Block List")
        print("7. Unblock an IP")
        print("8. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            if not running:
                running = True
                sniffer_thread = threading.Thread(target=start_sniffing)
                sniffer_thread.start()
                print("IDS Started...")
            else:
                print("IDS already running.")
        elif choice == "2":
            if running:
                running = False
                stop_sniffing()
                sniffer_thread.join()
                print("IDS Stopped.")
            else:
                print("IDS not running.")
        elif choice == "3":
            print("Live traffic shown in real-time during sniffing.")
        elif choice == "4":
            display_logs()
        elif choice == "5":
            show_blocked_ips()
        elif choice == "6":
            clear_blocked_ips()
        elif choice == "7":
            ip = input("Enter IP to unblock: ")
            unblock_ip(ip)
        elif choice == "8":
            if running:
                stop_sniffing()
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    cli()
