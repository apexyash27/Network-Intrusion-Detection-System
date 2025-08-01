import subprocess

blocked_ips = set()

def block_ip(ip):
    if ip not in blocked_ips:
        subprocess.call(["sudo", "iptables", "-A", "INPUT", "-s", ip, "-j", "DROP"])
        blocked_ips.add(ip)
        print(f"Blocked IP: {ip}")

def unblock_ip(ip):
    if ip in blocked_ips:
        subprocess.call(["sudo", "iptables", "-D", "INPUT", "-s", ip, "-j", "DROP"])
        blocked_ips.remove(ip)
        print(f"Unblocked IP: {ip}")
    else:
        print("IP not in blocked list.")

def show_blocked_ips():
    print("Blocked IPs:")
    for ip in blocked_ips:
        print(f"- {ip}")

def clear_blocked_ips():
    for ip in list(blocked_ips):
        unblock_ip(ip)
