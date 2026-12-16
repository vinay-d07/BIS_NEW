
import socket
import json
import uuid

HOST = "127.0.0.1"
PORT = 5001


def send_request(client, data):
    client.sendto(json.dumps(data).encode(), (HOST, PORT))

    try:
        packet, addr = client.recvfrom(2048)
    except (socket.timeout, ConnectionResetError):
        print("Server not responding. Check whether server is running.")
        raise

    if b"\n" in packet:
        header, content = packet.split(b"\n", 1)
        return json.loads(header.decode()), content

    return json.loads(packet.decode()), b""


def main():

    filename = input("Enter filename: ")
    req_id = str(uuid.uuid4())

    client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    client.settimeout(5)

    try:
        # Get file information
        header, _ = send_request(client, {
            "action": "get",
            "reqId": req_id,
            "filename": filename
        })

        if header["status"] != "ok":
            print("File not found!")
            return

        size = header["size"]
        chunks = header["chunk"]

        print("File size:", size)
        print("Total chunks:", chunks)

        content = bytearray()

        # Receive file chunks
        for i in range(chunks):

            header, data = send_request(client, {
                "action": "chunk",
                "reqId": req_id,
                "filename": filename,
                "index": i
            })

            if header["reqId"] != req_id:
                print("Invalid response")
                return

            content.extend(data)

            print("Received chunk:", i)

        output = "received_" + filename

        with open(output, "wb") as f:
            f.write(content)

        print("File received successfully!")
        print("Size:", len(content))

    except (socket.timeout, ConnectionResetError):
        print("File transfer failed!")

    finally:
        client.close()


if __name__ == "__main__":
    main()
