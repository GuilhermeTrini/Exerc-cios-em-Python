quantidade_termos = int(input())
ultimo = 0
penultimo = 0
for i in range(quantidade_termos):
    soma = ultimo + penultimo
    print(soma)
    if soma == ultimo:
        penultimo = 1
    else:
        penultimo = ultimo
    ultimo = soma