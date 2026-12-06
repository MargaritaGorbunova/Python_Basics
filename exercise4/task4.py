import sys

def print_pascal_triangle(n):
    triangle = []
    
    for i in range(n):
        row = [1] * (i + 1)
        # Заполняем внутренние элементы (для строк с индексом >= 2)
        for j in range(1, i):
            row[j] = triangle[i-1][j-1] + triangle[i-1][j]
        
        triangle.append(row)
        print(' '.join(map(str, row)))

def main():
    try:
        data = sys.stdin.readline().strip()
        
        if not data:
            print("Natural number was expected")
            return
        
        n = int(data)
        
        if n <= 0:
            print("Natural number was expected")
            return
        
        print_pascal_triangle(n)
        
    except ValueError:
        print("Natural number was expected")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()