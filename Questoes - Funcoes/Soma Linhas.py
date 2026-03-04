def somaColuna(coluna, linha, matriz):
    soma = 0
    coluna = coluna - 1
    linha -= 1
    for linha in matriz:
        soma += linha[coluna]
    return soma
matriz = [[1, 2, 3], [3, 4, 5]]
print(somaColuna(3, 1, matriz))