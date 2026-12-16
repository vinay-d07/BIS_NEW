
import json
import socket
from pathlib import Path
import os

HOST = "127.0.0.1"
PORT = 5001

FILE_DIR = Path("server_files")
CHUNK_SIZE = 1024


def send_req(ser, data, addr):
    ser.sendto(json.dumps(data).encode(), addr)


def main():
    FILE_DIR.mkdir(exist_ok=True)

    server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server.bind((HOST, PORT))

    print("UDP Server running...")

    while True:
        p, a = server.recvfrom(2048)

        try:
            req = json.loads(p.decode())

            act = req["action"]
            reqId = req["reqId"]
            filename = req["filename"]

            # Prevent directory traversal
            path = (FILE_DIR / filename).resolve()

            if path.parent != FILE_DIR.resolve():
                send_req(server, {
                    "status": "error",
                    "message": "Invalid filename"
                }, a)
                continue

            if not path.is_file():
                send_req(server, {
                    "status": "error",
                    "message": "File not found",
                    "reqId": reqId
                }, a)
                continue

            if act == "get":

                size = path.stat().st_size
                ch = (size + CHUNK_SIZE - 1) // CHUNK_SIZE

                send_req(server, {
                    "status": "ok",
                    "reqId": reqId,
                    "size": size,
                    "chunk": ch
                }, a)

            elif act == "chunk":

                idx = req["index"]

                with open(path, "rb") as f:
                    f.seek(idx * CHUNK_SIZE)
                    data = f.read(CHUNK_SIZE)

                header = json.dumps({
                    "reqId": reqId,
                    "index": idx
                }).encode()

                packet = header + b"\n" + data

                server.sendto(packet, a)

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
