import subprocess

tests = [
    # Тест 1: Пример из задания
    ("""2 3.0
5
1.2
-3""", "31.200", "Пример из задания: 5x² + 1.2x - 3, производная в x=3.0"),
    
    # Тест 2: Линейная функция
    ("""1 2.0
3
4""", "3.000", "3x + 4, производная = 3 в любой точке"),
    
    # Тест 3: Квадратичная функция
    ("""2 1.0
2
0
1""", "4.000", "2x² + 0x + 1, производная = 4x, в x=1: 4"),
    
    # Тест 4: Кубическая функция
    ("""3 2.0
1
0
0
5""", "12.000", "x³ + 5, производная = 3x², в x=2: 12"),
    
    # Тест 5: Константа (производная 0)
    ("""0 5.0
7""", "0.000", "Константа 7, производная = 0"),
    
    # Тест 6: Отрицательные коэффициенты
    ("""2 -1.0
-2
3
-4""", "7.000", "-2x² + 3x - 4, производная = -4x + 3, в x=-1: 4 + 3 = 7"),
    
    # Тест 7: Дробные коэффициенты 
    ("""3 0.5
1.5
-2.5
1.0
0.5""", "-0.375", "1.5x³ - 2.5x² + 1.0x + 0.5, производная = 4.5x² - 5x + 1, в x=0.5: 1.125 - 2.5 + 1 = -0.375"),
    
    # Тест 8: Большая степень
    ("""4 1.0
1
0
0
0
0""", "4.000", "x⁴, производная = 4x³, в x=1: 4"),
    
    # Тест 9: Ноль в точке
    ("""2 0.0
3
2
1""", "2.000", "3x² + 2x + 1, производная = 6x + 2, в x=0: 2"),
    
    # Тест 10: Отрицательная точка 
    ("""3 -2.0
1
1
1
1""", "9.000", "x³ + x² + x + 1, производная = 3x² + 2x + 1, в x=-2: 12 - 4 + 1 = 9"),
]

passed = 0
total = len(tests)

for i, (input_data, expected, description) in enumerate(tests, 1):
    print(f"\nТест {i}: {description}")
    
    lines = input_data.strip().split('\n')
    print(f"  Первая строка (N x): {lines[0]}")
    print(f"  Коэффициенты: {', '.join(lines[1:])}")
    
    result = subprocess.run(
        ['python3', 'task9.py'],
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
        
        if abs(output_float - expected_float) < 0.001:
            print("ОК")
            passed += 1
        else:
            print(f"НЕ ВЕРНО (разница: {abs(output_float - expected_float):.3f})")
    except:
        if output == expected:
            print("ОК")
            passed += 1
        else:
            print("НЕ ВЕРНО")
    
    if result.stderr:
        print(f"STDERR: {result.stderr.strip()}")

print(f"ИТОГ: Пройдено {passed} из {total} тестов")