countA = 0
countB = 0
countC = 0
mensagem = input()
for i in mensagem:
    if i == 'a' or i == 'A':
        countA += 1
    elif i == 'b' or i == 'B':
        countB += 1
    elif i == 'c' or i == 'C':
        countC += 1
print(countA, countB, countC, sep=('\n'))