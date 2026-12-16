from socket import socket
host = "127.0.0.1"
port = 3000

client = socket.socket()
client.connect((host, port))

fileName = input("ENTER THE FILE NAME : ")

client.send(fileName.encode())

data = b""

while True:
    chunk = client.recv(4096)

    if not chunk:
        break

    data += chunk

print(data.decode(errors="replace"))

client.close()
