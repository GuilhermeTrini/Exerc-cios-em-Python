crime_delator = str(input())

if crime_delator == 'roubo' or crime_delator == 'tráfico':
    valor_delator = float(input())
    crime_delatado = str(input())
    if crime_delatado == 'roubo' or crime_delatado == 'tráfico':
        valor_delatado = float(input())
        if crime_delator == 'roubo' and crime_delatado == 'roubo':
            if valor_delatado > (valor_delator*5):
                print('Delação concedida.')
            else:
                print('Delação rejeitada.')
        elif crime_delator == 'roubo' and crime_delatado == 'tráfico':
            if valor_delatado > (valor_delator*3):
                print('Delação concedida.')
            else:
                print('Delação rejeitada.')
        elif crime_delator == 'tráfico' and crime_delatado == 'tráfico':
            if valor_delatado > (valor_delator*5):
                print('Delação concedida.')
            else:
                print('Delação rejeitada.')
    elif crime_delator == 'tráfico' or crime_delator == 'roubo' and crime_delatado == 'homicídio':
        print('Delação concedida.')
    else:
        print('Crime inválido.')
elif crime_delator == 'homicídio':
    crime_delatado = str(input())
    if crime_delatado == 'tráfico' or crime_delatado == 'roubo':
        valor_delatado = float(input())
        print('Delação rejeitada.')
    if crime_delatado == 'homicídio':
        print('Delação concedida.')
else:
    print('Crime inválido.')