number = int(input())
denominador1 = -2
denominador2 = 0
count = 0
soma = 0
while number > 0:
    denominador1 += 4
    denominador2 += 4
    count += 1
    divisao = number/(denominador1*denominador2)
    soma += divisao
    number -= 1
print(f'{soma:.4f}')