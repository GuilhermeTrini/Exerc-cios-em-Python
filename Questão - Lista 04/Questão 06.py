alt = float(input(''))
sex = input('')

if sex == 'M':
    print('O peso ideal é: {}kg'.format((72.7 * alt) - 58))
else:
    print('O peso ideal é: {}'.format((62.1 * alt) - 44.7))
    
