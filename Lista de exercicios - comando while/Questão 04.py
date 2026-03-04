contagem = 0
while True:
    nome = input()
    print(nome)
    contagem = contagem + 1
    if nome == 'fim':
        break
print(f'No total, {contagem - 1} alunos compareceram à aula.)
    