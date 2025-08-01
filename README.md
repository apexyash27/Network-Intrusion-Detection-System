# Intrusion Detection System (IDS) using Python & Scapy

A lightweight Intrusion Detection System built with Python and Scapy to detect **Port Scanning** and **OS Fingerprinting** attempts on your system. This project captures and analyzes network packets in real-time and logs suspicious activities for monitoring and prevention.

---

## Project Structure

```
├── main.py              # CLI interface to run the IDS
├── monitor.py           # Sniffer that captures TCP packets
├── detection.py         # Detection logic for Port Scans and OS Fingerprinting
├── prevention.py        # Blocks intruding IP addresses using iptables
├── logger.py            # Logs detected intrusions to a file
├── ids.log   # Output log file of intrusion attempts
└── README.md            # This file
```

---

## Features

- **Real-time Packet Sniffing** using Scapy
- **Port Scanning Detection** (e.g., using Nmap)
- **OS Fingerprinting Detection**
- **IP Blocking** via `iptables`
- **Intrusion Logging** to `ids.log`
- CLI interface to start/stop monitoring and view logs

---

## Setup Instructions

1. **Clone the repo** or download the files into a folder:

   ```bash
   git clone <your-repo-url>
   cd IDS
   ```

2. **Install Dependencies**

   Ensure Python 3.10+ is installed. Then install required Python packages:

   ```bash
   pip install scapy
   ```

3. **Run with Root Privileges**

   Scapy requires root access for sniffing and IP blocking.

   ```bash
   sudo python3 main.py
   ```

---

## How It Works

### Port Scanning Detection
Detects if a source IP tries to connect to **more than 3 unique ports within 30 seconds**, which is suspicious behavior typical of tools like Nmap.

### OS Fingerprinting Detection
Analyzes TCP flag combinations. If an IP sends **more than 5 unique flag combinations within 20 seconds**, it's flagged for OS fingerprinting.

### IP Blocking
Detected IPs are blocked using `iptables` to prevent further communication.

### Logging
All detections are saved in `ids.log` in the following format:
```
[2025-04-07 14:15:23] Port Scanning detected from 192.168.0.100 - Ports: [22, 80, 443, 21] within 30s
```

---

## Usage Guide

Once you run:

```bash
sudo python3 main.py
```

You’ll see a menu:

```
1. Start Monitoring
2. Stop Monitoring
3. View Logs
4. Exit
Enter choice:
```

### Start Monitoring

Starts real-time sniffing of TCP packets.

### Stop Monitoring

Gracefully stops sniffing.

### View Logs

Displays the contents of `ids.log`.

---

## Testing the IDS

### Find your IP address:
```bash
hostname -I
```

### Run a Port Scan/attack from another terminal:
```bash
sudo nmap -sS <your-ip>
Run simulate_attack.py
```

If your IDS is running, you should see detection logs printed and written to file.

---

## Notes

- This is a basic IDS meant for educational/demo purposes.
- For real-world use, consider:
  - Multi-protocol analysis (UDP, ICMP)
  - Advanced threat detection (DoS, DNS spoofing)
  - Log rotation and alerting systems
  - Integration with a dashboard (like Kibana)

---

## Credits

This assignment project was implemented with reference to Scapy tutorials and network security principles. Special thanks to [Scapy Documentation](https://scapy.readthedocs.io/) for making packet manipulation so easy in Python.
