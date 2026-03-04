produto=int(input(''))

if produto == 1:
    print('Norte')
elif produto == 2:
    print('Sul')
elif produto == 3:
    print('Sudeste')
elif produto == 4:
    print('Nordeste')
elif produto == (5 or 6):
    print ('Centro-Oeste')
elif 10 <= produto <= 15:
    print('Centro-Oeste')
else:
    print('Importado')
                        