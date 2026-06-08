import socket
import threading
HOST = '127.0.0.1'
PORT = 55555

nickname = input("Lütfen sohbette görünecek adınızı girin: ")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

def receive():
    while True:
        try:
            # Sunucudan gelen mesajı al
            message = client.recv(1024).decode('utf-8')

            if message == 'NICK':
                client.send(nickname.encode('utf-8'))
            else:
                print(message)
        except:
            print("[!] Sunucu ile bağlantı koptu!")
            client.close()
            break

def write():
    while True:
        message = f'{nickname}: {input("")}'
        try:
            client.send(message.encode('utf-8'))
        except:
            client.close()
            break

receive_thread = threading.Thread(target=receive)
receive_thread.start()

write()