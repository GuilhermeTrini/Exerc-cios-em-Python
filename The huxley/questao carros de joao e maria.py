resposta = input()
ano = 0
velocidade = 0
count = 0
soma = 0
maiorVel = 0
maiorAno = 0
media = 0
if resposta != 'n' and resposta != 'N':
    while resposta != 'n' and resposta != 'N':
        ano = int(input())
        velocidade = float(input())
        count += 1
        resposta = input()
        soma += velocidade
        media = soma/count
        if maiorVel <= velocidade:
            maiorVel = velocidade
        if maiorAno <= ano:
            maiorAno = ano
    print(f'{maiorVel:.2f}\n{maiorAno}\n{media:.2f}')
else:
    print('zero')