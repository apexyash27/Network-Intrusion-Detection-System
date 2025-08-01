import socket
import time
import random

def simulate_port_scan(target_ip, ports):
    print(f"[+] Simulating Port Scan on {target_ip} ...")
    for port in ports:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.3)
            s.connect((target_ip, port))
        except:
            pass
        finally:
            s.close()
        time.sleep(0.5)  # keep within your 15s time window

def simulate_os_fingerprinting(target_ip, port):
    print(f"[+] Simulating OS Fingerprinting on {target_ip}:{port} ...")
    # Send TCP packets with random flag combinations
    from scapy.all import IP, TCP, send

    flags_list = ['S', 'A', 'F', 'R', 'P', 'U']
    combinations = random.sample(flags_list, 6)  # 6 combinations to trigger detection

    for flag in combinations:
        pkt = IP(dst=target_ip)/TCP(dport=port, flags=flag)
        send(pkt, verbose=False)
        print(f"  Sent TCP packet with flag: {flag}")
        time.sleep(1)

if __name__ == "__main__":
    TARGET_IP = "10.42.0.33"
    PORT_SCAN_PORTS = [21, 22, 23, 25, 53, 80, 443, 110]
    FINGERPRINT_PORT = 80  # use a common open port

    simulate_port_scan(TARGET_IP, PORT_SCAN_PORTS)
    time.sleep(5)  # brief pause
    simulate_os_fingerprinting(TARGET_IP, FINGERPRINT_PORT)

    print("\n[+] Attack Simulation Complete!")
