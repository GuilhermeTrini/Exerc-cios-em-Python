frase = input()
letra = input()
countLetra = 0
for i in frase:
    if i == letra:
        countLetra += 1
print(countLetra)