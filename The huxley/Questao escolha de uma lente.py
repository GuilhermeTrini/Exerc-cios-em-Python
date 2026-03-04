marca = input()
menor_preco = -1
preco = -1
while marca != 'sair':
    alcance = int(input())
    validade = input()
    if validade == 'U':
        fungos = input()
        avarias = input()
        if fungos == 'N' and avarias == 'N' and alcance >= 300:
            preco = float(input())
    elif validade == 'N' and alcance >= 300:
        if marca == 'Nikkor' or marca == 'Sigma':
            preco = float(input())
    if menor_preco > preco or menor_preco == -1:
        menor_preco = preco
        melhor_opcao = marca
    marca = input()
    
print(melhor_opcao)
print(menor_preco)