matricula = int(input())
soma = 0
count = 0
menor = 11
while matricula != 999:
    cre = float(input())
    soma += cre
    count += 1
    media = soma/count
    if menor >= cre or menor == -1:
        menor = cre
        matriculado = matricula
    matricula = int(input())
print(matriculado)
print(f'{media:.2f}')