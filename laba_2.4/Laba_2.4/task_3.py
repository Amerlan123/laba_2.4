def process_numbers(input_file, output_file):
    divisor = 73 ** 2 + 29
    changes = 0

    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    result = []
    for line in lines:
        parts = line.split()
        new_parts = []
        for p in parts:
            try:
                x = int(p)
                if x % 7 == 0:
                    new_parts.append(f"{x * 100 / divisor:.2f}")
                    changes += 1
                else:
                    new_parts.append(p)
            except ValueError:
                new_parts.append(p)
        result.append(' '.join(new_parts))

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(result))

    print(f"Готово! Изменено: {changes} чисел")
    print(f"Результат: {output_file}")


if __name__ == "__main__":
    import os

    os.makedirs('resource', exist_ok=True)

    with open('resource/numbers.txt', 'w', encoding='utf-8') as f:
        f.write("7 14 21 28 35 42 49\n")
        f.write("1 2 3 4 5 6 7 8 9 10\n")
        f.write("100 105 200 210 300\n")

    process_numbers('resource/numbers.txt', 'resource/numbers_processed.txt')

    print("\nРезультат:")
    with open('resource/numbers_processed.txt', 'r', encoding='utf-8') as f:
        print(f.read())