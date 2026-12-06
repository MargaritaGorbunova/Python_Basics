number = input()
is_palindrom = True

for i in range(len(number) // 2):
    if number[i] != number[len(number) - 1 - i]:
        is_palindrom = False

print(is_palindrom)