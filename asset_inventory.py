import platform
import socket
import uuid

print("Cybersecurity Lab Information")
print("==============================")

hostname = socket.gethostname()
ip_address = socket.gethostbyname(hostname)
mac_address = hex(uuid.getnode())
operating_system = platform.system()
version = platform.release()

print("Hostname:", hostname)
print("IP Address:", ip_address)
print("MAC Address:", mac_address)
print("Operating System:", operating_system)
print("Version:", version)

# Create the report
report = f"""
Cybersecurity Lab Information
==============================

Hostname: {hostname}
IP Address: {ip_address}
MAC Address: {mac_address}
Operating System: {operating_system}
Version: {version}
"""

# Save report to text file
with open("cybersecurity_report.txt", "w") as file:
    file.write(report)

print("\nReport successfully saved!")
print("File Name: system_report.txt")
