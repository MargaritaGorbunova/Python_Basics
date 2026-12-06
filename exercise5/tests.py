import subprocess

tests = [
    # Тест 1: Пример из задания (отрицательное)
    ("-14.97", "-29.940", "Отрицательное число из примера"),
    
    # Тест 2: Пример из задания (положительное с +)
    ("+19.2", "38.400", "Положительное с плюсом из примера"),
    
    # Тест 3: Простое целое
    ("5", "10.000", "Целое число"),
    
    # Тест 4: Отрицательное целое
    ("-7", "-14.000", "Отрицательное целое"),
    
    # Тест 5: Положительное без знака
    ("3.14", "6.280", "Положительное без знака"),
    
    # Тест 6: Отрицательное дробное
    ("-2.5", "-5.000", "Отрицательное дробное"),
    
    # Тест 7: Ноль
    ("0", "0.000", "Ноль"),
    
    # Тест 8: Ноль с плюсом
    ("+0", "0.000", "Ноль с плюсом"),
    
    # Тест 9: Ноль с минусом
    ("-0", "0.000", "Ноль с минусом (должен быть 0)"),
    
    # Тест 10: Дробное с ведущими нулями
    ("001.5", "3.000", "С ведущими нулями"),
    
    # Тест 11: Дробное с нулями в конце
    ("2.500", "5.000", "С нулями в конце"),
    
    # Тест 12: Маленькое дробное
    ("0.001", "0.002", "Маленькое число"),
    
    # Тест 13: Большое число
    ("123456.789", "246913.578", "Большое число"),
    
    # Тест 14: Только дробная часть (на самом деле 0.5)
    (".5", "1.000", "Только дробная часть"),
    
    # Тест 15: Только целая часть с точкой
    ("42.", "84.000", "Целое с точкой в конце"),
    
    # Тест 16: С плюсом и дробной частью
    ("+123.456", "246.912", "С плюсом"),
]

passed = 0
total = len(tests)

for i, (input_data, expected, description) in enumerate(tests, 1):
    print(f"\nТест {i}: {description}")
    print(f"  Ввод: '{input_data}'")
    
    result = subprocess.run(
        ['python3', 'task5.py'],
        input=input_data + "\n",
        capture_output=True,
        text=True
    )
    
    output = result.stdout.strip()
    
    print(f"Ожидалось: {expected}")
    print(f"Получено:  {output}")
    
    try:
        output_float = float(output)
        expected_float = float(expected)
        
        if abs(output_float - expected_float) < 0.001:  # погрешность 0.001
            print("ОК")
            passed += 1
        else:
            print(f"НЕ ВЕРНО (разница: {abs(output_float - expected_float):.3f})")
    except:
        if output == expected:
            print("НЕ ВЕРНО")
            passed += 1
        else:
            print("НЕ ВЕРНО")
    
    if result.stderr:
        print(f"  Ошибка: {result.stderr.strip()}")

print(f"ИТОГ: Пройдено {passed} из {total} тестов")

print("ТЕСТЫ НА ОШИБКИ ВВОДА")

error_tests = [
    ("abc", "Некорректный ввод"),
    ("1.2.3", "Две точки"),
    ("--5", "Два знака"),
    ("5a", "Буква в числе"),
    (" ", "Пустая строка"),
]

error_passed = 0
error_total = len(error_tests)

for input_data, description in error_tests:
    print(f"\nТест: {description}")
    print(f"  Ввод: '{input_data}'")
    
    result = subprocess.run(
        ['python3', 'task5.py'],
        input=input_data + "\n",
        capture_output=True,
        text=True
    )
    
    output = result.stdout.strip()
    print(f"  Вывод программы: {output}")
    
        if output:
        error_passed += 1

print(f"\nДополнительные тесты: показали вывод {error_passed} из {error_total}")