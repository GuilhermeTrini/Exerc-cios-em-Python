countMaior = 0
countMenor = 0
nota = []
soma = 0
media = 0
numeroAlunos = int(input())
if numeroAlunos <= 20000:
    for i in range(numeroAlunos):
        notas = int(input())
        nota.append(notas)
        soma += notas
media = soma/numeroAlunos
for notas in nota:
    if notas > media * 1.1:
        countMaior += 1
    elif notas < media * 0.9:
        countMenor += 1
print(f'{media:.2f}')
print(countMaior)
print(countMenor)