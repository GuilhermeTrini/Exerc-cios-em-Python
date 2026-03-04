texto = input()
if texto == 'sim' or texto == 'nao':
    print(f'Sua resposta foi : {texto}')
else:
    while True:
        print('Erro! Digite novamente')