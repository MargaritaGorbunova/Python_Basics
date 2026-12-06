line = input().strip()

sign = -1 if line[0] == '-' else 1
if line[0] in '+-':
    line = line[1:]

if '.' in line:
    integer_part, fractional_part = line.split('.')
else:
    integer_part, fractional_part = line, ""

number = 0

for x in integer_part:
    number = number * 10 + ord(x) - ord('0')

if fractional_part:
    frac = 0
    for x in fractional_part:
        frac = frac * 10 + (ord(x)- ord('0'))
    number += frac / (10 ** len(fractional_part))

number = sign * number

result = number * 2

print(result)
