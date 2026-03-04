numeros = []
menor = 0
posicao = 0
tamanho = int(input())
if 1 < tamanho < 1000:
    entrada = input().split()
    for i in range (tamanho):
        numeros.append(int(entrada[i]))
        if menor > numeros[i] or menor == 0:
            menor = numeros[i]
            posicao = i
print(f'Menor valor: {menor}')
print(f'Posicao: {posicao}')