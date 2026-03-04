cidade = input().lower()
maior = 0
menor = -1
menos = -1
destino = 'a'
if cidade != 'fim':
    while cidade != 'fim':
        distancia = int(input())
        passagem = float(input())
        if passagem * 2 <= 300:
                if maior < distancia:
                    maior = distancia
                    destino = cidade
        if menor >= passagem or menor == -1:
            menor = passagem
        cidade = input().lower()
    if destino != 'a':
        print(destino.upper())
else:
    print('SEM DESTINO')
if menor*2 > 300:
    print('SEM DESTINO')