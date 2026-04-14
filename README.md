# 📦 Python-Port-Scanner
Python port scanner (PoC) with banner grabbing and socket-based scanning.


## 📌 About the Script

This is a simple Python port scanner built for learning and experimentation. It is intentionally kept minimal so beginners can understand how port scanning and basic banner grabbing work without getting overwhelmed by complex features. The goal is to demonstrate core networking concepts using Python’s socket module.

Check out the [script](https://github.com/ctrl-sid2099/Python-Port-Scanner/blob/main/port_scanner.py) for more details.

## ⚙️ How It Works

The script uses Python’s socket module to attempt TCP connections to a target IP across selected ports.

 - It first resolves the target (IP/domain) into an IP address
 - Based on user input, it selects either common ports or a full port range
 - For each port, it tries to establish a connection using connect_ex()
 - If the connection succeeds (result == 0), the port is considered open
 - After connecting, it sends a small message to the server
 - If the server responds, the script reads and displays the returned data (banner)
 - The banner may contain useful information about the service running on that port

## 📄 Working Screenshot

<img width="855" height="542" alt="port-scanner" src="https://github.com/user-attachments/assets/09f6c514-bd74-4eb0-aa13-79450a327b53" />

## ⚠️ Disclaimer

These scripts are intended for educational purposes only and were tested in controlled, legal lab environments. The author is not responsible for any misuse or unethical use of this code.

## 👤 Author

ctrl-sid2099



