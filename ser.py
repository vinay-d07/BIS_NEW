
from socket import socket, AF_INET, SOCK_STREAM
import os
from pathlib import Path
host = "127.0.0.1"
port = 3000

FILE_DIR = Path("server_files").resolve()

def han(conn,add):

    print("conn : ",add)

    with conn:
        fn = conn.recv(4096).decode().strip()

        fp = FILE_DIR / fn
    
        if os.path.isfile(fp):
           with open(fp,"rb") as f:
               while True:
                d = f.read(4096)
                if not d:
                   break
                conn.sendall(d)
           print("FILE SENT")
        else:
            conn.sendall(b"NOT_FOUND")


def main():

    server = socket(AF_INET,SOCK_STREAM)
    server.bind((host,port))
    server.listen(5)
    
    print("LISTENING________")

    while True:
        conn , add = server.accept()
        han(conn,add)

main()