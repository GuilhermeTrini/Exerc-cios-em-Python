divisores = 0
number = int(input())
dividendo = 1
while dividendo <= number:
    if number % dividendo == 0:
        divisores += 1
    dividendo += 1
if divisores == 2 or number == 1:
    print(f'{number} é um número primo!')
else:
    print(f'{number} NÃO é um número primo!')
    
    