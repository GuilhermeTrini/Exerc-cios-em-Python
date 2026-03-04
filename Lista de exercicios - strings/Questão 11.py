string = 'TACESWAATATAT'
contagem = []
for caractere in string:
    if caractere not in contagem:
        contador = 0
        for c in string:
            if c == caractere:
                contador += 1
        print(caractere, contador)
        contagem.append(caractere)