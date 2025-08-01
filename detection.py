from scapy.all import TCP, IP
from prevention import block_ip
from logger import log_intrusion
from collections import defaultdict
from datetime import datetime, timedelta

port_scan_tracker = defaultdict(list)
os_fp_tracker = defaultdict(list)

def analyze_packet(packet):
    if packet.haslayer(IP) and packet.haslayer(TCP):
        ip = packet[IP].src
        dst_port = packet[TCP].dport
        flags = packet[TCP].flags
        print(f"[DEBUG] Packet from {ip} to port {dst_port}, flags: {flags}")
        timestamp = datetime.now()

        # Port Scan Detection
        
        port_scan_tracker[ip].append((dst_port, timestamp))
        port_scan_tracker[ip] = [(p, t) for p, t in port_scan_tracker[ip] if (timestamp - t).seconds <= 30]
        unique_ports = {p for p, _ in port_scan_tracker[ip]}

        if len(unique_ports) > 3:
            log_intrusion("Port Scanning", ip, list(unique_ports), "15s")
            block_ip(ip)
            port_scan_tracker[ip] = []  # Reset to avoid re-logging

        # OS Fingerprinting
        flag_combo = str(flags)
        os_fp_tracker[ip].append((flag_combo, timestamp))
        os_fp_tracker[ip] = [(f, t) for f, t in os_fp_tracker[ip] if (timestamp - t).seconds <= 20]
        unique_flags = {f for f, _ in os_fp_tracker[ip]}

        if len(unique_flags) > 5:
            log_intrusion("OS Fingerprinting", ip, list(unique_flags), "20s")
            block_ip(ip)
            os_fp_tracker[ip] = []
