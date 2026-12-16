
import socket
import json
import uuid

HOST = "127.0.0.1"
PORT = 5001


def send_request(client, data):
    client.sendto(json.dumps(data).encode(), (HOST, PORT))
    packet, addr = client.recvfrom(2048)

    if b"\n" in packet:
        header, content = packet.split(b"\n", 1)
        return json.loads(header.decode()), content

    return json.loads(packet.decode()), b""


def main():

    filename = input("Enter filename: ")
    req_id = str(uuid.uuid4())

    client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    client.settimeout(5)

    # Get file information
    header, _ = send_request(client, {
        "action": "get",
        "id": req_id,
        "filename": filename
    })

    if header["status"] != "OK":
        print("File not found!")
        return

    size = header["size"]
    chunks = header["chunks"]

    content = b""

    # Receive file chunks
    for i in range(chunks):

        header, data = send_request(client, {
            "action": "chunk",
            "id": req_id,
            "filename": filename,
            "index": i
        })

        content += data

    with open("received_" + filename, "wb") as f:
        f.write(content)

    print("File received successfully!")
    print("Size:", size)

    client.close()


if __name__ == "__main__":
    main()
