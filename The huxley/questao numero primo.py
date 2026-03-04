number = int(input())
count = 1
contador_zero = 0
while number != -1:
    while count <= number:
        divisao = number%count
        count += 1
        if divisao == 0:
            contador_zero += 1
    if contador_zero == 2:
        print('1')
    else:
        print('0')
    contador_zero = 0
    count = 1
    number = int(input())