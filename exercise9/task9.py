import sys

n, x = map(float, sys.stdin.readline().split())
n = int(n)

coefs = []
for _ in range(n + 1):
    coefs.append(float(sys.stdin.readline()))

result = 0
for i in range(n):
    power = n - i
    result += power * coefs[i] * (x ** (power - 1))

print(f"{result:.3f}")