import socket
import threading

HOST = '127.0.0.1'
PORT = 55555

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []
nicknames = []

print(f"[*] Sunucu {HOST}:{PORT} üzerinde dinlemede...")

def broadcast(message):
    for client in clients:
        try:
            client.send(message)
        except:
            remove_client(client)

def handle_client(client):
    while True:
        try:
            message = client.recv(1024)
            if message:
                broadcast(message)
            else:
                remove_client(client)
                break
        except:
            remove_client(client)
            break

def remove_client(client):
    if client in clients:
        index = clients.index(client)
        clients.remove(client)
        client.close()
        nickname = nicknames[index]
        broadcast(f"[-] {nickname} sohbetten ayrıldı.".encode('utf-8'))
        nicknames.remove(nickname)
        print(f"[*] {nickname} bağlantıyı kesti.")

def receive_connections():
    while True:
        client, address = server.accept()
        print(f"[*] {str(address)} ile bağlantı kuruldu.")

        client.send("NICK".encode('utf-8'))
        nickname = client.recv(1024).decode('utf-8')
        nicknames.append(nickname)
        clients.append(client)

        print(f"[*] Kullanıcı adı: {nickname}")
        broadcast(f"[+] {nickname} sohbete katıldı!\n".encode('utf-8'))
        client.send("Sunucuya başarıyla bağlandınız!\n".encode('utf-8'))

        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

receive_connections()