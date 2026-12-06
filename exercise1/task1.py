input_vector1 = input()
input_vector2 = input()

math_vector1 = [float(x) for x in input_vector1.split()]
math_vector2 = [float(x) for x in input_vector2.split()]

scalar = sum(math_vector1[i] * math_vector2[i] for i in range(len(math_vector1)))


print(scalar)