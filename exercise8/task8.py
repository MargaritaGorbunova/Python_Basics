import sys

n = int(sys.stdin.readline())
numbers = set()

for _ in range(n):
    num = int(sys.stdin.readline())
    numbers.add(num)

print(len(numbers))