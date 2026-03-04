def buscarMelhorPior(vendendores):
    maiorVendas = 0
    menorVendas = -1
    melhorPiorVendedor = [[0],[0]]

    for i in range(len(vendedores)):
        for s in range(len(vendedores[i])):
            if vendedores[i][1] >= maiorVendas:
                maiorVendas = vendedores[i][1]
                melhorPiorVendedor[0] = vendedores[i]
            if vendedores[i][1] <= menorVendas or menorVendas == -1:
                menorVendas = vendedores[i][1]
                melhorPiorVendedor[1] = vendedores[i]
    print('Melhor vendedor: {}'.format(melhorPiorVendedor[0][0]))
    print('Vendas: R$ {:.2f}'.format(melhorPiorVendedor[0][1]))
    print('Unidade: {}'.format(melhorPiorVendedor[0][2]))
    print('Gerente: {}'.format(melhorPiorVendedor[0][3]))
    print('')
    print('Pior vendedor: {}'.format(melhorPiorVendedor[1][0]))
    print('Vendas: R$ {:.2f}'.format(melhorPiorVendedor[1][1]))
    print('Unidade: {}'.format(melhorPiorVendedor[1][2]))
    print('Gerente: {}'.format(melhorPiorVendedor[1][3]))
    print('')

def buscarVendedor(vendendores):
    nome = 0
    while nome != 'ok':
        posicao = 0
        nome = input()
        if nome == 'ok':
            break
        else:
            print('')
        for i in range(len(vendedores)):
            if nome in vendedores[i]:
                print('Nome: {}'.format(vendedores[i][0]))
                print('Vendas: R$ {:.2f}'.format(vendedores[i][1]))
                print('Unidade: {}'.format(vendedores[i][2]))
                print('Gerente: {}'.format(vendedores[i][3]))
                break
            elif nome not in vendedores[i] and i == len(vendedores) -1:
                print('NAO ENCONTRADO')

vendedores = []
quantidade = int(input())
for i in range(quantidade):
    nome = input()
    valorVendas = float(input())
    trabalho = int(input())
    gerente = input()
    vendedores.append([nome, valorVendas, trabalho, gerente])
buscarMelhorPior(vendedores)
buscarVendedor(vendedores)
