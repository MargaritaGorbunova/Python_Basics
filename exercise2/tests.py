import subprocess

tests = [
    ("1143411", "True"),      # палиндром из задания
    ("12321", "True"),        # палиндром
    ("12345", "False"),       # не палиндром
    ("1", "True"),            # одна цифра - всегда палиндром
    ("11", "True"),           # две одинаковые цифры
    ("12", "False"),          # две разные цифры
    ("123321", "True"),       # четное количество цифр
    ("123456", "False"),      # четное количество, не палиндром
    ("1001", "True"),         # палиндром с нулями
    ("10001", "True"),        # палиндром с нулями
    ("1234554321", "True"),   # длинный палиндром
    ("1234567890", "False"),  # длинный не палиндром
    ("0", "True"),            # ноль
    ("1010", "False"),        # не палиндром
    ("2222", "True"),         # все цифры одинаковые
]

passed = 0
total = len(tests)

for i, (number, expected) in enumerate(tests, 1):
    result = subprocess.run(
        ['python3', 'task2.py'],
        input=number + "\n", 
        capture_output=True,
        text=True
    )
    
    output = result.stdout.strip()
    
    print(f"\nТест {i}:")
    print(f"Входное число: {number}")
    print(f"Ожидалось: {expected}")
    print(f"Получено: {output}")
    
    if output == expected:
        print("ОК")
        passed += 1
    else:
        print("НЕ ВЕРНО")
    
print(f"ИТОГ: Пройдено {passed} из {total} тестов")
