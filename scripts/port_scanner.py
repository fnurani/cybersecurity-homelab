#!/usr/bin/env python3
"""
Simple Port Scanner
Author: Your Name
Description: A basic TCP port scanner built to understand how Nmap works under the hood.
Usage: python3 port_scanner.py <target> <start_port> <end_port>
Example: python3 port_scanner.py 127.0.0.1 1 1000
"""

import socket
import sys
from datetime import datetime


def scan_port(target: str, port: int) -> bool:
    """Try to connect to a port. Returns True if open."""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((target, port))
        sock.close()
        return result == 0
    except socket.error:
        return False


def scan_range(target: str, start_port: int, end_port: int):
    """Scan a range of ports on the target."""
    print("-" * 50)
    print(f"  Scanning Target : {target}")
    print(f"  Port Range      : {start_port} - {end_port}")
    print(f"  Started at      : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 50)

    open_ports = []

    for port in range(start_port, end_port + 1):
        if scan_port(target, port):
            try:
                service = socket.getservbyport(port)
            except OSError:
                service = "unknown"
            print(f"  [OPEN]  Port {port:5d}  ({service})")
            open_ports.append(port)

    print("-" * 50)
    print(f"  Scan complete. {len(open_ports)} open port(s) found.")
    print("-" * 50)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python3 port_scanner.py <target> <start_port> <end_port>")
        print("Example: python3 port_scanner.py 127.0.0.1 1 1000")
        sys.exit(1)

    target_host = sys.argv[1]
    start = int(sys.argv[2])
    end = int(sys.argv[3])

    try:
        target_ip = socket.gethostbyname(target_host)
    except socket.gaierror:
        print(f"Error: Could not resolve hostname '{target_host}'")
        sys.exit(1)

    scan_range(target_ip, start, end)
