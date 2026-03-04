count = 0
media = 0
soma = 0
jovem = -1
jogadorJovem = ''
velho = 0
jogadorVelho = 0
while count <= 11:
    jogadores = input()
    if jogadores == 'sair':
        break
    idade = int(input())
    posicao = input()
    count += 1
    soma += idade
    if jovem > idade or jovem == -1:
        jovem = idade
        jogadorJovem = jogadores
    if velho < idade:
        velho = idade
        posicaoVelho = posicao
media = soma/count
print(jogadorJovem)
print(posicaoVelho)
print(f'{media:.1f}')