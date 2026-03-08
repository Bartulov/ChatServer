import socket
import threading
import os

clients = []

def handle_client(client_socket):
    while True:
        try:
            msg = client_socket.recv(1024).decode()
            broadcast(msg, client_socket)
        except:
            if client_socket in clients:
                clients.remove(client_socket)
            client_socket.close()
            break

def broadcast(message, sender_socket):
    for client in clients:
        if client != sender_socket:
            try:
                client.send(message.encode())
            except:
                client.close()
                if client in clients:
                    clients.remove(client)

# Render oferă portul prin variabila de mediu PORT
port = int(os.environ.get("PORT", 5000))

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("0.0.0.0", port))
server.listen()

print(f"Server pornit pe portul {port}...")

while True:
    client_socket, addr = server.accept()
    print(f"Conectat: {addr}")
    clients.append(client_socket)
    thread = threading.Thread(target=handle_client, args=(client_socket,))
    thread.start()
