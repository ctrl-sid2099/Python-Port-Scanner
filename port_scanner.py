import socket

target = input("target IP: ")

try:
    target = socket.gethostbyname(target)
except socket.gaierror:
    print("Invalid target. Exiting.")
    exit()

mode = input("Enter 1 (common ports) or 2 (all ports): ")

common_ports = [21, 22, 23, 25, 53, 80]

if mode == "1":
    ports_to_scan = common_ports
elif mode == "2":
    ports_to_scan = range(1, 65536)
else:
    print("Invalid option")
    exit()

for port in ports_to_scan:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.settimeout(1)

        try:
            result = client.connect_ex((target, port))
        except socket.error:
            continue

        if result == 0:
            print("port :", port, "is open.")

            try:
                client.send(b"Hello\r\n")
                banner = client.recv(1024)
                print("Banner:", banner.decode(errors="ignore").strip())
            except:
                print("No banner received")
