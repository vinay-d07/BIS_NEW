
import socket
import json
from pathlib import Path

HOST = "127.0.0.1"
PORT = 5001

FILE_DIR = Path("server_files")
CHUNK_SIZE = 1024


def send_json(server, data, addr):
    server.sendto(json.dumps(data).encode(), addr)


def main():

    FILE_DIR.mkdir(exist_ok=True)

    server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server.bind((HOST, PORT))

    print("UDP Server Started...")

    while True:

        packet, addr = server.recvfrom(2048)
        req = json.loads(packet.decode())

        action = req["action"]
        filename = req["filename"]
        req_id = req["id"]

        path = FILE_DIR / filename

        if action == "get":

            if not path.is_file():
                send_json(server, {"id": req_id, "status": "ERROR"}, addr)
                continue

            size = path.stat().st_size
            chunks = (size + CHUNK_SIZE - 1) // CHUNK_SIZE

            send_json(server, {
                "id": req_id,
                "status": "OK",
                "size": size,
                "chunks": chunks
            }, addr)

        elif action == "chunk":

            index = req["index"]

            with open(path, "rb") as f:
                f.seek(index * CHUNK_SIZE)
                data = f.read(CHUNK_SIZE)

            header = json.dumps({
                "id": req_id,
                "index": index
            }).encode()

            server.sendto(header + b"\n" + data, addr)


if __name__ == "__main__":
    main()
