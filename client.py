import socket

HOST = "127.0.0.1"
PORT = 5005

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

sock.connect((HOST, PORT))
print("Sunucuya bağlanıldı.")

welcome = sock.recv(1024).decode("utf-8")
print(f"Sunucu: {welcome}")

num1 = sock.recv(1024).decode("utf-8")
print(f"Sunucu: {num1}", end =" ")
number1 = input("-> ")
sock.sendall(number1.encode("utf-8"))

num2 = sock.recv(1024).decode("utf-8")
print(f"Sunucu: {num2}", end= " ")
number2 = input("-> ")
sock.sendall(number2.encode("utf-8"))

toplam = sock.recv(1024).decode("utf-8")
print(f"Sunucu: {toplam}")

sock.close()
print("Bağlantı kapatıldı.")

