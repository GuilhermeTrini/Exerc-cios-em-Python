freq= int(input(''))
nota= float(input(''))
if freq < 75:
    print('Reprovado')
else:
    if 75 <= freq <= 100:
        if nota < 3:
            print('Reprovado')
        else:
            if 75 <= freq <= 100:
                if 3 <= nota <= 7:
                    print('Final')
                else:
                    if 75 <= freq <= 100:
                        if 7 <= nota <= 10:
                            print('Aprovado')
                        
                
                
