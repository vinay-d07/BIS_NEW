# Client udp

from socket import *

serverName = "127.0.0.1"
serverPort = 12000
clientSocket = socket(AF_INET, SOCK_DGRAM)
sentence = input("\nEnter file name: ")
clientSocket.sendto(bytes(sentence, "utf-8"), (serverName, serverPort))
filecontents, serverAddress = clientSocket.recvfrom(2048)
print("\nReply from Server:\n")
print(filecontents.decode("utf-8"))
clientSocket.close()


# Server udp

from socket import *

serverPort = 12000
serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind(("127.0.0.1", serverPort))
print("The server is ready to receive")

while 1:
    sentence, clientAddress = serverSocket.recvfrom(2048)
    sentence = sentence.decode("utf-8")
    file = open(sentence, "r")
    con = file.read(2048)
    serverSocket.sendto(bytes(con, "utf-8"), clientAddress)
    print("\nSent contents of", end=" ")
    print(sentence)
    file.close()


# Client tcp

from socket import *

serverName = "127.0.0.1"
serverPort = 12000
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort))
sentence = input("\nEnter file name: ")
clientSocket.send(sentence.encode())
filecontents = clientSocket.recv(1024).decode()
print("\nFrom Server:\n")
print(filecontents)
clientSocket.close()


# Server tcp


from socket import *

serverName = "127.0.0.1"
serverPort = 12000
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind((serverName, serverPort))
serverSocket.listen(1)

while 1:
    print("The server is ready to receive")
    connectionSocket, addr = serverSocket.accept()
    sentence = connectionSocket.recv(1024).decode()
    file = open(sentence, "r")
    l = file.read(1024)
    connectionSocket.send(l.encode())
    print("\nSent contents of " + sentence)
    file.close()
    connectionSocket.close()



# Crc


def crc(data, poly, mode):
    op = list(data)
    if mode == 1:
        # Append 16 zeros (len(poly) - 1) for sender mode
        op.extend(["0"] * (len(poly) - 1))

    # Perform modulo-2 XOR division with the generator polynomial
    for i in range(len(op) - len(poly) + 1):
        if op[i] == "1":
            for j in range(len(poly)):
                op[i + j] = "0" if op[i + j] == poly[j] else "1"

    return "".join(op)


poly = "10001000000100001"

ip = input("Enter the input message in binary:\n")
remainder = crc(ip, poly, 1)[len(ip) :]
transmitted = ip + remainder
print("The transmitted message is:", transmitted)

recv = input("\nEnter the received message in binary:\n")
check = crc(recv, poly, 0)

if "1" not in check:
    print("No error in data")
else:
    print("Error in data transmission has occurred")



# Leaking bucket


import random, time

packets = [random.randint(1, 5) * 10 for _ in range(10)]
print("Packets:", packets)

o_rate = int(input("Output rate: "))
b_size = int(input("Bucket size: "))
rem = 0

for p in packets:
    if p + rem > b_size:
        print(f"\nPacket {p}B REJECTED ({'Exceeds bucket size' if p > b_size else 'Bucket full'})")
    else:
        rem += p
        p_time = random.randint(1, 3) * 10
        print(f"\nIncoming: {p}B | Buffered: {rem}B | Time: {p_time}")
        for clk in range(10, p_time + 1, 10):
            time.sleep(1)
            if rem > 0:
                tx = min(rem, o_rate)
                rem -= tx
                print(f"Transmitted: {tx}B | Remaining: {rem}B")
            else:
                print(f"Time left: {p_time - clk} | No packets to transmit!")
