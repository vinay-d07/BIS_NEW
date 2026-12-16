from socket import socket
host = "127.0.0.1"
port = 3000

client = socket()

client.connect((host,port))

fn = input("ENTER : ")

client.send(fn.encode())

data = b""

while True:
    chunk = client.recv(4096)
    if not chunk:
        break
    data+=chunk
print(data)