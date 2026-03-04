nomes = []
menor = []
maior = [0]
for i in range(10):
    nome = input()
    nomes.append(nome)
    if len(nome) < len(menor) or len(menor) == 0:
        menor = nome
    if len(nome) > len(maior):
        maior = nome
nomes.sort()
ordem = [menor, maior]
ordem.sort()
print(ordem [0],'\n' + ordem[1])