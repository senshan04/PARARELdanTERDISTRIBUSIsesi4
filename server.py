import socket

# Membuat socket server
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Menentukan IP dan port server
host = '127.0.0.1'  # IP server (localhost)
port = 5000

# Mengikat alamat IP dan port ke socket server
server_socket.bind((host, port))

# Mendengarkan koneksi masuk
server_socket.listen(1)
print(f"Server mendengarkan di {host}:{port}")

# Menerima koneksi dari client
client_socket, addr = server_socket.accept()
print(f"Mendapatkan koneksi dari {addr}")

# Menerima pesan dari client
while True:
    message = client_socket.recv(1024).decode()
    if not message:
        break
    print(f"Pesan dari client: {message}")

    # Mengirim balasan ke client
    response = f"Server menerima pesan: {message}"
    client_socket.send(response.encode())

# Menutup koneksi
client_socket.close()
server_socket.close()