import subprocess

tests = [
    ("1.0 2.0 3.0", "4.0 5.0 6.0", "32.0"),
    ("0 0 0", "1 2 3", "0.0"),
    ("-1 -2 -3", "4 5 6", "-32.0"),
    ("1.5 2.5 3.5", "0.5 1.5 2.5", "13.25"),
    ("1 0 0", "0 1 0", "0.0"),
    ("2 2 2", "2 2 2", "12.0"),
    ("1000 2000 3000", "4000 5000 6000", "32000000.0"),
    ("1 2.5 3", "0.5 2 1.5", "10.0"),
]

passed = 0
total = len(tests)

for i, (vector1, vector2, expected) in enumerate(tests, 1):
    input_data = f"{vector1}\n{vector2}\n"
    
    result = subprocess.run(
        ['python3', 'task1.py'],
        input=input_data,
        capture_output=True,
        text=True
    )
    
    output = result.stdout.strip()
    
    print(f"\nТест {i}:")
    print(f"Вектор 1: {vector1}")
    print(f"Вектор 2: {vector2}")
    print(f"Ожидалось: {expected}")
    print(f"Получено: {output}")
    
    if output == expected:
        print("ОК")
        passed += 1
    else:
        print("НЕВЕРНО")

print(f"ИТОГ: Пройдено {passed} из {total} тестов")