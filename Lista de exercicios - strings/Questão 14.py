string1 = 'AABBEFAATT'
string2 = 'BE'
posicao = 0
menorPos = -1
if string2 in string1:
    for c in string1:
        posicao += 1
        for l in string1:
            if c + l == string2:
                if menorPos > posicao or menorPos == -1:
                    menorPos = posicao
print(menorPos)