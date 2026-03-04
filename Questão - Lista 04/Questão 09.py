idade=int(input(''))
if idade < 12:
    print('Criança')
else:
    if 12 <= idade <= 17:
        print('Adolescente')
    else:
        if 18 <= idade <= 59:
            print('Adulto')
        else:
            print('Idoso')