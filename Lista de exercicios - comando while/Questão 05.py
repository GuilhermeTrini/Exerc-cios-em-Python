soma = 0
num1 = int(input())
while num1 < 0 or num1 > 100:
    num1 = int(input())
    
num2 = int(input())
while num2 < 0 or num2 > 100:
    num2 = int(input())
soma = num1 + num2
print(f'A soma dos valores é: {soma}')