import socket
import sys

def scan_port(target_ip, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        s.settimeout(1.0)

        result = s.connect_ex((target_ip, port))

        if result == 0:
            print(f"[+] Port {port} is OPEN")

        s.close()

    except socket.error:
        pass


target_host = input("Enter the target IP or Domain: ")

try:
    start_port = int(input("Enter the starting port (e.g., 1): "))
    end_port = int(input("Enter the ending port (e.g., 100): "))
except ValueError:
    print("[!] Please enter valid numbers for the ports.")
    sys.exit()


try:
    target_ip = socket.gethostbyname(target_host)
except socket.gaierror:
    print("\n[!] Hostname could not be resolved.")
    sys.exit()

print("-" * 50)
print(f"Scanning Target: {target_ip}")
print("-" * 50)


for port in range(start_port, end_port +1):
    scan_port(target_ip, port)

print("\nScan complete.")

