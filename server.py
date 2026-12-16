
from pathlib import Path
from socket import AF_INET, SOCK_STREAM
import os
import socket

host = "127.0.0.1"
port = 3000

FILE_DIR = Path("server_files").resolve()

def handleClient(conn, add):

    print(f"ADDRESS : {add}")

    with conn:
        filename = conn.recv(1024).decode().strip()

        filepath = FILE_DIR / filename

        if os.path.isfile(filepath):

            with open(filepath, "rb") as file:

                while True:
                    data = file.read(4096)

                    if not data:
                        break

                    conn.sendall(data)

            print("File sent successfully!")

        else:
            conn.sendall(b"File not found!")


def main():

    FILE_DIR.mkdir(exist_ok=True)

    server = socket.socket(AF_INET, SOCK_STREAM)

    server.bind((host, port))
    server.listen(5)

    print("Server waiting for connection...")

    while True:
        conn, add = server.accept()
        handleClient(conn, add)


if __name__ == "__main__":
    main()
