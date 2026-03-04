'''
#Questão 1
lista = ['ovos, leite, banana, sabao liquido, nescau']
print(*lista)

#Questão 2
lista = []
print(lista)

#Quetão 3
lista = []
lista.append('A')
lista.append('B')
lista.append(12)
print(lista)

#Questão 4 a)
lista = []
lista.append('A')
lista.append('B')
lista.append(12)
lista.pop()
print(lista)

#Questão 4 b)
lista = []
lista.append('A')
lista.append('B')
lista.append(12)
lista.remove('A')
print(lista)

#Questão 4 c)
lista = []
lista.append('A')
lista.append('B')
lista.append(12)
del lista[0]
print(lista)

#Questão 5
count = 0
soma = 0
maior = 0
menor = -1
idades = []
idade = 0
media = 0
while idade >= 0:
    idade = int(input())
    if idade >= 0:
        idades.append(idade)
        idade = int(input())
        count += 1
        soma += idade
        media = soma/count
        if maior <= idade:
            maior = idade
        elif menor >= idade or menor == 0:
            menor = idade
print(*idades, sep = '\n')
print(menor)
print(maior)
print(media)

#Questão 6
n = int(input())
lista_alunos = []
for i in range(n):
    nome = input()
    pontuacao = int(input())
    if pontuacao >= 80:
        lista_alunos.append(nome)
        lista_alunos.append(pontuacao)
print(lista_alunos)
'''