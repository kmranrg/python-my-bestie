"""Client for the echo server. Type q to quit."""
import socket

HOST = "127.0.0.1"
PORT = 5000


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((HOST, PORT))
        print(f"Connected to {HOST}:{PORT}")

        while True:
            message = input("--> ")
            if message == "q":
                break
            client.sendall(message.encode("utf-8"))
            reply = client.recv(1024).decode("utf-8")
            print(f"Server says: {reply}")

    print("Goodbye!")


if __name__ == "__main__":
    main()
