import socket

# Membuat socket client
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Menentukan IP dan port server
host = '127.0.0.1'  # IP server (localhost)
port = 5000

# Menghubungkan ke server
try:
    client_socket.connect((host, port))
    print("Terhubung ke server!")
except ConnectionRefusedError:
    print("Gagal terhubung ke server. Pastikan server sudah berjalan.")
    exit()

# Mengirim pesan ke server
while True:
    message = input("Masukkan pesan untuk server (ketik 'exit' untuk keluar): ")
    if message.lower() == 'exit':
        break
    client_socket.send(message.encode())

    # Menerima balasan dari server
    response = client_socket.recv(1024).decode()
    print(f"Balasan dari server: {response}")

# Menutup koneksi
client_socket.close()