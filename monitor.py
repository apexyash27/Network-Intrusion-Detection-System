from scapy.all import sniff
from detection import analyze_packet

stop_flag = False

def packet_callback(packet):
    print("[DEBUG] Packet sniffed...")
    analyze_packet(packet)

def start_sniffing():
    global stop_flag
    stop_flag = False
    print("[INFO] Sniffing started. Press Ctrl+C or choose option to stop.")
    try:
        sniff(filter="tcp", prn=packet_callback, stop_filter=lambda x: stop_flag, store=0)
    except Exception as e:
        print(f"[ERROR] Sniffing failed: {e}")

def stop_sniffing():
    global stop_flag
    stop_flag = True
    print("[INFO] Sniffing stopped.")
