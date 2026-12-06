import subprocess
import os
import json

tests = [
    # Тест 1: Пример из задания
    ("Пример из задания",
     """{
  "list1": [
    {
      "title": "Titanic",
      "year": 1998
    },
    {
      "title": "Taxi 2",
      "year": 2000
    },
    {
      "title": "Avatar",
      "year": 2009
    }
  ],
  "list2": [
    {
      "title": "Terminator",
      "year": 1984
    },
    {
      "title": "Home Alone",
      "year": 1993
    },
    {
      "title": "Spider-Man",
      "year": 2002
    }
  ]
}""",
     """{
  "list0": [
    {
      "title": "Terminator",
      "year": 1984
    },
    {
      "title": "Home Alone",
      "year": 1993
    },
    {
      "title": "Titanic",
      "year": 1998
    },
    {
      "title": "Taxi 2",
      "year": 2000
    },
    {
      "title": "Spider-Man",
      "year": 2002
    },
    {
      "title": "Avatar",
      "year": 2009
    }
  ]
}"""),
    
    # Тест 2: Пустые списки
    ("Пустые списки",
     """{
  "list1": [],
  "list2": []
}""",
     """{
  "list0": []
}"""),
    
    # Тест 3: Только list1 не пустой
    ("Только list1 не пустой",
     """{
  "list1": [
    {"title": "Movie A", "year": 2000},
    {"title": "Movie B", "year": 2005}
  ],
  "list2": []
}""",
     """{
  "list0": [
    {
      "title": "Movie A",
      "year": 2000
    },
    {
      "title": "Movie B",
      "year": 2005
    }
  ]
}"""),
    
    # Тест 4: Только list2 не пустой
    ("Только list2 не пустой",
     """{
  "list1": [],
  "list2": [
    {"title": "Movie X", "year": 1995},
    {"title": "Movie Y", "year": 2010}
  ]
}""",
     """{
  "list0": [
    {
      "title": "Movie X",
      "year": 1995
    },
    {
      "title": "Movie Y",
      "year": 2010
    }
  ]
}"""),
    
    # Тест 5: Фильмы с одинаковыми годами
    ("Фильмы с одинаковыми годами",
     """{
  "list1": [
    {"title": "Film A", "year": 2000},
    {"title": "Film B", "year": 2000}
  ],
  "list2": [
    {"title": "Film C", "year": 2000},
    {"title": "Film D", "year": 2001}
  ]
}""",
     """{
  "list0": [
    {
      "title": "Film A",
      "year": 2000
    },
    {
      "title": "Film B",
      "year": 2000
    },
    {
      "title": "Film C",
      "year": 2000
    },
    {
      "title": "Film D",
      "year": 2001
    }
  ]
}"""),
    
    # Тест 6: Один элемент в каждом списке
    ("Один элемент в каждом списке",
     """{
  "list1": [
    {"title": "Old Movie", "year": 1990}
  ],
  "list2": [
    {"title": "New Movie", "year": 2020}
  ]
}""",
     """{
  "list0": [
    {
      "title": "Old Movie",
      "year": 1990
    },
    {
      "title": "New Movie",
      "year": 2020
    }
  ]
}"""),
    
    # Тест 7: Некорректный JSON
    ("Некорректный JSON",
     """{
  "list1": [
    {"title": "Movie", "year": 2000
  ],
  "list2": []
}""",
     "Invalid input"),
    
    # Тест 8: Пустой файл
    ("Пустой файл",
     "",
     "Empty file"),
    
    # Тест 9: Нет поля year
    ("Нет поля year",
     """{
  "list1": [
    {"title": "Movie"}
  ],
  "list2": []
}""",
     "Invalid input"),
    
    # Тест 10: Нет поля title
    ("Нет поля title",
     """{
  "list1": [
    {"year": 2000}
  ],
  "list2": []
}""",
     "Invalid input"),
    
    # Тест 11: Неправильный тип year (строка)
    ("Неправильный тип year",
     """{
  "list1": [
    {"title": "Movie", "year": "2000"}
  ],
  "list2": []
}""",
     "Invalid input"),
    
    # Тест 12: Неправильный тип title (число)
    ("Неправильный тип title",
     """{
  "list1": [
    {"title": 123, "year": 2000}
  ],
  "list2": []
}""",
     "Invalid input"),
    
    # Тест 13: Неотсортированный list1
    ("Неотсортированный list1",
     """{
  "list1": [
    {"title": "Movie B", "year": 2005},
    {"title": "Movie A", "year": 2000}
  ],
  "list2": []
}""",
     "Invalid input"),
    
    # Тест 14: Неотсортированный list2
    ("Неотсортированный list2",
     """{
  "list1": [],
  "list2": [
    {"title": "Movie Y", "year": 2010},
    {"title": "Movie X", "year": 2005}
  ]
}""",
     "Invalid input"),
    
    # Тест 15: Сложный случай с перемешиванием
    ("Сложный случай с перемешиванием",
     """{
  "list1": [
    {"title": "A", "year": 1980},
    {"title": "C", "year": 2000},
    {"title": "E", "year": 2020}
  ],
  "list2": [
    {"title": "B", "year": 1990},
    {"title": "D", "year": 2010}
  ]
}""",
     """{
  "list0": [
    {
      "title": "A",
      "year": 1980
    },
    {
      "title": "B",
      "year": 1990
    },
    {
      "title": "C",
      "year": 2000
    },
    {
      "title": "D",
      "year": 2010
    },
    {
      "title": "E",
      "year": 2020
    }
  ]
}"""),
]

passed = 0
total = len(tests)

for i, (name, content, expected) in enumerate(tests, 1):
    print(f"\nТест {i}: {name}")
    
    with open('input.txt', 'w', encoding='utf-8') as f:
        f.write(content)
    
    lines = content.strip().split('\n')
    if lines and lines[0]:
        print("  Содержимое input.txt:")
        for line in lines[:5]:
            if line.strip():
                print(f"    {line[:80]}")
        if len(lines) > 5:
            print(f"    ... и еще {len(lines)-5} строк")
    else:
        print("  Содержимое input.txt: (пусто)")
    
    result = subprocess.run(
        ['python3', 'task6.py'],
        capture_output=True,
        text=True
    )
    
    output = result.stdout.strip()
    
    print(f"\n  Ожидаемый вывод:")
    if isinstance(expected, str) and expected.startswith('{'):
        exp_lines = expected.split('\n')
        for line in exp_lines[:5]:
            print(f"    {line}")
        if len(exp_lines) > 5:
            print(f"    ... и еще {len(exp_lines)-5} строк")
    else:
        print(f"    {expected}")
    
    print(f"\n  Полученный вывод:")
    out_lines = output.split('\n')
    for line in out_lines[:10]:
        if line:
            print(f"    {line[:80]}")
    if len(out_lines) > 10:
        print(f"    ... и еще {len(out_lines)-10} строк")
    
    if expected.startswith('{') and output.startswith('{'):
        try:
            expected_json = json.loads(expected)
            output_json = json.loads(output)
            if expected_json == output_json:
                print("\nОК")
                passed += 1
            else:
                print("\nНЕ ВЕРНО (JSON не совпадает)")
        except:
            if output == expected:
                print("\nОК")
                passed += 1
            else:
                print("\nНЕ ВЕРНО")
    else:
        if output == expected:
            print("\nОК")
            passed += 1
        else:
            print("\nНЕ ВЕРНО")
    
    if result.stderr:
        print(f"  STDERR: {result.stderr.strip()}")

print(f"ИТОГ: Пройдено {passed} из {total} тестов")