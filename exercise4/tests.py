import subprocess

tests = [
    # Тест 1: Пример из задания
    ("5", 
     """1
1 1
1 2 1
1 3 3 1
1 4 6 4 1""", 
     "Базовый пример"),
    
    # Тест 2: 1 строка
    ("1", 
     "1", 
     "Одна строка"),
    
    # Тест 3: 2 строки
    ("2", 
     """1
1 1""", 
     "Две строки"),
    
    # Тест 4: 3 строки
    ("3", 
     """1
1 1
1 2 1""", 
     "Три строки"),
    
    # Тест 5: 6 строк
    ("6", 
     """1
1 1
1 2 1
1 3 3 1
1 4 6 4 1
1 5 10 10 5 1""", 
     "Шесть строк"),
    
    # Тест 6: 7 строк
    ("7", 
     """1
1 1
1 2 1
1 3 3 1
1 4 6 4 1
1 5 10 10 5 1
1 6 15 20 15 6 1""", 
     "Семь строк"),
    
    # Тест 7: Ноль (ошибка)
    ("0", 
     "Natural number was expected", 
     "Ноль - не натуральное число"),
    
    # Тест 8: Отрицательное число (ошибка)
    ("-5", 
     "Natural number was expected", 
     "Отрицательное число"),
    
    # Тест 9: Буква (ошибка)
    ("f", 
     "Natural number was expected", 
     "Буква вместо числа"),
    
    # Тест 10: Пустая строка (ошибка)
    ("", 
     "Natural number was expected", 
     "Пустая строка"),
    
    # Тест 11: Число с пробелами
    ("  3  ", 
     """1
1 1
1 2 1""", 
     "Число с пробелами"),
    
    # Тест 12: Большое число (10 строк)
    ("10", 
     """1
1 1
1 2 1
1 3 3 1
1 4 6 4 1
1 5 10 10 5 1
1 6 15 20 15 6 1
1 7 21 35 35 21 7 1
1 8 28 56 70 56 28 8 1
1 9 36 84 126 126 84 36 9 1""", 
     "Десять строк"),
]

passed = 0
total = len(tests)

for i, (input_data, expected, description) in enumerate(tests, 1):
    print(f"\nТест {i}: {description}")
    print(f"  Ввод: '{input_data}'")
    
    result = subprocess.run(
        ['python3', 'task4.py'],
        input=input_data + "\n",
        capture_output=True,
        text=True
    )
    
    output = result.stdout.strip()
    
    print(f"Ожидалось:\n{expected}")
    print(f"Получено:\n{output}")
    
    if output == expected:
        print("ОК")
        passed += 1
    else:
        print("НЕ ВЕРНО")


print(f"ИТОГ: Пройдено {passed} из {total} тестов")


