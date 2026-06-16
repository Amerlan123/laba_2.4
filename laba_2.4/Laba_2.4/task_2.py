def process_file(input_file, output_file, key=0x55):
    with open(input_file, 'rb') as f:
        data = f.read()

    result = bytearray()
    for byte in data:
        shifted = ((byte << 2) | (byte >> 6)) & 0xFF
        result.append(shifted ^ key)

    with open(output_file, 'wb') as f:
        f.write(result)

    print(f"Готово: {input_file} -> {output_file} ({len(data)} байт)")


def encrypt_file(input_file, output_file, key=0x55):
    print("\n ШИФРОВАНИЕ ")
    process_file(input_file, output_file, key)


def decrypt_file(input_file, output_file, key=0x55):
    print("\n ДЕШИФРОВАНИЕ ")
    process_file(input_file, output_file, key)


if __name__ == "__main__":
    import os

    os.makedirs('resource', exist_ok=True)

    with open('resource/test.txt', 'w', encoding='utf-8') as f:
        f.write("Hello World! 123")

    encrypt_file('resource/test.txt', 'resource/encrypted.bin', 0x55)
    decrypt_file('resource/encrypted.bin', 'resource/decrypted.txt', 0x55)

    with open('resource/test.txt', 'rb') as f:
        orig = f.read()
    with open('resource/decrypted.txt', 'rb') as f:
        dec = f.read()

    if orig == dec:
        print("\n УСПЕХ! Файлы совпадают")
    else:
        print("\n ОШИБКА!")