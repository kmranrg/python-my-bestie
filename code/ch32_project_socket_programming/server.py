"""Echo server: sends every message back in capital letters."""
import socket

HOST = "127.0.0.1"   # this computer only
PORT = 5000


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind((HOST, PORT))
        server.listen()
        print(f"Server listening on {HOST}:{PORT}")

        connection, address = server.accept()
        with connection:
            print(f"Connected by {address[0]}")
            while True:
                data = connection.recv(1024)
                if not data:
                    break
                message = data.decode("utf-8")
                print(f"Received: {message}")
                reply = f"ECHO: {message.upper()}"
                connection.sendall(reply.encode("utf-8"))
        print("Client disconnected. Server closed.")


if __name__ == "__main__":
    main()
