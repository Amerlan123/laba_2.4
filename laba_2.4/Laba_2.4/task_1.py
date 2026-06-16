import struct


def parse_binary_file(filename):
    try:
        with open(filename, 'rb') as f:
            signature = f.read(4)
            if signature != b'DATA':
                print("Ошибка: неверная сигнатура")
                return

            version = struct.unpack('<H', f.read(2))[0]
            num_records = struct.unpack('<I', f.read(4))[0]

            print(f"Версия: {version}")
            print(f"Записей: {num_records}")
            print("-" * 40)

            temps = []
            active = 0

            for i in range(num_records):
                timestamp = struct.unpack('<Q', f.read(8))[0]
                record_id = struct.unpack('<I', f.read(4))[0]
                temp_raw = struct.unpack('<h', f.read(2))[0]
                flags = struct.unpack('<B', f.read(1))[0]

                temp = temp_raw / 100.0
                temps.append(temp)

                if flags & 0x01:
                    active += 1

                print(f"Запись {i + 1}: ID={record_id}, Темп={temp:.2f}°C, Флаги={flags:08b}")

            print("-" * 40)
            if temps:
                print(f"Средняя температура: {sum(temps) / len(temps):.2f}°C")
            print(f"Активных флагов: {active}")

    except FileNotFoundError:
        print(f"Файл {filename} не найден")
    except Exception as e:
        print(f"Ошибка: {e}")


if __name__ == "__main__":
    parse_binary_file("resource/data.bin")