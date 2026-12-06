import subprocess

tests = [
    # Тест 1: Пример из задания
    ("""10
5
3
7
3
6
3
5
2
9
4""", "7", "Пример из задания"),
    
    # Тест 2: Все числа разные
    ("""5
1
2
3
4
5""", "5", "Все числа разные"),
    
    # Тест 3: Все числа одинаковые
    ("""4
7
7
7
7""", "1", "Все числа одинаковые"),
    
    # Тест 4: Одно число
    ("""1
42""", "1", "Одно число"),
    
    # Тест 5: Смесь повторяющихся
    ("""6
10
20
10
30
20
40""", "4", "Смесь повторяющихся (10,20,30,40)"),
    
    # Тест 6: Отрицательные числа
    ("""4
-5
-3
-5
-1""", "3", "Отрицательные числа (-5,-3,-1)"),
    
    # Тест 7: Ноль и положительные
    ("""5
0
1
0
2
0""", "3", "Ноль и положительные (0,1,2)"),
    
    # Тест 8: Большие числа
    ("""4
1000000
999999
1000000
1000001""", "3", "Большие числа"),
    
    # Тест 9: Много повторений
    ("""8
1
1
2
2
3
3
4
4""", "4", "Много повторений (1,2,3,4)"),
    
    # Тест 10: Все возможные в одном
    ("""7
-10
-10
0
5
5
5
100""", "4", "Смесь (-10,0,5,100)"),
]

passed = 0
total = len(tests)

for i, (input_data, expected, description) in enumerate(tests, 1):
    print(f"\nТест {i}: {description}")
    
    lines = input_data.strip().split('\n')
    print(f"Первое число (N): {lines[0]}")
    print(f"Числа: {', '.join(lines[1:5])}" + ("..." if len(lines) > 5 else ""))
    
    result = subprocess.run(
        ['python3', 'task8.py'],
        input=input_data + "\n",
        capture_output=True,
        text=True
    )
    
    output = result.stdout.strip()
    
    print(f"Ожидалось: {expected}")
    print(f"Получено:  {output}")
    
    if output == expected:
        print("ОК")
        passed += 1
    else:
        print("НЕ ВЕРНО")
    
    if result.stderr:
        print(f"  STDERR: {result.stderr.strip()}")

print(f"ИТОГ: Пройдено {passed} из {total} тестов")

print("ГРАНИЧНЫЕ ТЕСТЫ")

edge_tests = [
    ("""0""", "0", "N = 0 (нет чисел)"),
    ("""1
-1000000""", "1", "Минимальное число"),
    ("""1
1000000""", "1", "Максимальное число"),
]

edge_passed = 0
edge_total = len(edge_tests)

for input_data, expected, description in edge_tests:
    print(f"\nТест: {description}")
    print(f"Ввод: {input_data.replace(chr(10), '; ')}")
    
    result = subprocess.run(
        ['python3', 'task8.py'],
        input=input_data + "\n",
        capture_output=True,
        text=True
    )
    
    output = result.stdout.strip()
    
    print(f"Ожидалось: {expected}")
    print(f"Получено:  {output}")
    
    if output == expected:
        print("ОК")
        edge_passed += 1
    else:
        print("НЕ ВЕРНО")

print(f"Граничные тесты: пройдено {edge_passed} из {edge_total}")