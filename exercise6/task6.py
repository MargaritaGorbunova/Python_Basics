import json

try:
    with open('input.txt', encoding='utf-8') as f:
        content = f.read().strip()
    
    if not content:
        print("Empty file")
        exit()
    
    data = json.loads(content)
    list1, list2 = data['list1'], data['list2']
    
    for m in list1 + list2:
        if not (isinstance(m, dict) and 'title' in m and 'year' in m and
                isinstance(m['title'], str) and isinstance(m['year'], int)):
            print("Invalid input")
            exit()
    
    for i in range(1, len(list1)):
        if list1[i]['year'] < list1[i-1]['year']:
            print("Invalid input")
            exit()
    for i in range(1, len(list2)):
        if list2[i]['year'] < list2[i-1]['year']:
            print("Invalid input")
            exit()
    
    merged = sorted(list1 + list2, key=lambda x: x['year'])
    print(json.dumps({"list0": merged}, ensure_ascii=False, indent=2))
    
except FileNotFoundError:
    print("Empty file")
except (json.JSONDecodeError, KeyError, TypeError):
    print("Invalid input")