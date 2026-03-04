notas = []
nomes = []
distancias = []
soma = 0
media = 0
maiorDist = 0
nomeDist = 0
posicao = 0
count = 0
for i in range(5):
    nota = float(input())
    nome = input()
    notas.append(nota)
    nomes.append(nome)
    soma += nota
media = soma/5
for nota in notas:
    if nota > media:
        distancias.append(nota - media)
        if maiorDist < (nota - media):
            maiorDist = nota - media
            nomeDist = nomes[count]
            posicao = count
    else:
        distancias.append (media - nota)
        if maiorDist < (media - nota):
            maiorDist = media - nota
            nomeDist = nomes[count]
            posicao = count
    count += 1
notas.sort()
notas = [f'{x:.2f}' for x in notas]
distancias = [f'{x:.2f}' for x in distancias]
print(*notas[::-1])
print(f'{media:.2f}')
print(*distancias)
print(nomeDist)
print(posicao)