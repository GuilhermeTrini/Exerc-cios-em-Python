maior = 0
while True:
    number = int(input())
    if number == 0:
        break
    if maior == 0 or number > maior:
        maior = number
print(f'Maior: {maior}')