import socket
import os
import struct
import threading


def encrypt_file(input_file, output_file, key=0x55):
    with open(input_file, 'rb') as f:
        data = f.read()
    result = bytearray()
    for byte in data:
        shifted = ((byte << 2) | (byte >> 6)) & 0xFF
        result.append(shifted ^ key)
    with open(output_file, 'wb') as f:
        f.write(result)


def create_binary(output_file):
    with open(output_file, 'wb') as f:
        f.write(b'DATA')
        f.write(struct.pack('<H', 1))
        f.write(struct.pack('<I', 1))
        f.write(struct.pack('<Q', 1234567890))
        f.write(struct.pack('<I', 1))
        f.write(struct.pack('<h', 2500))
        f.write(struct.pack('<B', 1))


data_dir = "resource/server_files"
os.makedirs(data_dir, exist_ok=True)


def handle_client(client, addr):
    print(f"Клиент: {addr}")
    try:
        while True:
            cmd = client.recv(1024).decode()
            if not cmd:
                break

            if cmd == "UPLOAD":
                filename = client.recv(1024).decode()
                data = b""
                while True:
                    chunk = client.recv(4096)
                    if b"EOF" in chunk:
                        data += chunk.replace(b"EOF", b"")
                        break
                    data += chunk

                bin_name = filename.replace('.json', '.bin').replace('.xml', '.bin')
                bin_path = os.path.join(data_dir, bin_name)
                create_binary(bin_path)
                encrypt_file(bin_path, bin_path)
                client.send(b"OK")
                print(f" {bin_path}")

            elif cmd == "LIST":
                files = [f for f in os.listdir(data_dir) if f.endswith('.bin')]
                client.send('\n'.join(files).encode() if files else b"empty")

            elif cmd == "DOWNLOAD":
                filename = client.recv(1024).decode()
                filepath = os.path.join(data_dir, filename)
                if os.path.exists(filepath):
                    with open(filepath, 'rb') as f:
                        client.send(f.read())
                    client.send(b"EOF")
                else:
                    client.send(b"NOT_FOUND")
    except:
        pass
    finally:
        client.close()


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('localhost', 8888))
server.listen(5)
print("Сервер запущен localhost:8888")

while True:
    client, addr = server.accept()
    threading.Thread(target=handle_client, args=(client, addr)).start()