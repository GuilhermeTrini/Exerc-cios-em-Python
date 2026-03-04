def matrizQuadrada(n,m,lista):
    if n == m:
        somaDiagonalSec = 0
        for i in range(n):
            somaDiagonalSec += lista[n - 1 - i][n -1 - i]
    return somaDiagonalSec
lista = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
n = 3
m = 3
print(matrizQuadrada(n,m,lista))
