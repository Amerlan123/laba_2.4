import socket
import os

def upload(client, filepath):
    filename = os.path.basename(filepath)
    client.send(b"UPLOAD")
    client.send(filename.encode())
    with open(filepath, 'rb') as f:
        client.send(f.read())
    client.send(b"EOF")
    print("Ответ:", client.recv(1024).decode())

def list_files(client):
    client.send(b"LIST")
    resp = client.recv(4096).decode()
    print("\nФайлы на сервере:")
    if resp == "empty":
        print("  Нет файлов")
    else:
        for f in resp.split('\n'):
            print(f"  {f}")

def download(client, filename):
    if not filename.endswith('.bin'):
        filename += '.bin'
    client.send(b"DOWNLOAD")
    client.send(filename.encode())
    data = b""
    while True:
        chunk = client.recv(4096)
        if chunk.endswith(b"EOF"):
            data += chunk[:-3]
            break
        data += chunk
    if data == b"NOT_FOUND":
        print("Файл не найден")
    else:
        os.makedirs("downloaded", exist_ok=True)
        with open(f"downloaded/{filename}", 'wb') as f:
            f.write(data)
        print(f" Скачан: downloaded/{filename}")

os.makedirs('resource', exist_ok=True)
with open('resource/test.json', 'w') as f:
    f.write('{"test": 123}')

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('localhost', 8888))
print("Подключено!")

while True:
    print("\n1 - Загрузить")
    print("2 - Список")
    print("3 - Скачать")
    print("4 - Выход")
    c = input("Выбор: ")
    if c == '1':
        upload(client, 'resource/test.json')
    elif c == '2':
        list_files(client)
    elif c == '3':
        download(client, input("Имя файла: "))
    elif c == '4':
        break

client.close()