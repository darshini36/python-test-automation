import socket

target = "google.com"

ports = [80, 443, 22, 21]

print(f"Scanning ports for {target}...\n")

for port in ports:
    s = socket.socket()
    s.settimeout(1)

    result = s.connect_ex((target, port))

    if result == 0:
        print(f"Port {port} is OPEN")
    else:
        print(f"Port {port} is CLOSED")

    s.close()