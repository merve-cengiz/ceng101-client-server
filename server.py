import socket

HOST = "127.0.0.1"
PORT = 5005
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print(f"Sunucu {HOST}:{PORT} adresinde dinliyor...")

conn, addr = server.accept()
print(f"Bağlantı geldi: {addr}")

conn.sendall("1. Sayı: ".encode("utf-8"))
num1 = conn.recv(1024).decode("utf-8").strip()
number1 = float(num1)

conn.sendall("2. Sayı: ".encode("utf-8"))
num2 = conn.recv(1024).decode("utf-8").strip()
number2 = float(num2)

toplam = number1 + number2
print(f"Gelen sayılar: {number1} ve {number2} -> Sonuç: {toplam}")
conn.sendall(f"Sonuç: {number1} + {number2} = {toplam}".encode("utf-8"))

conn.close()
server.close()
print("İstemci bağlantısı kapandı.")
