n = int(input(''))
L= n%4 == 0
if n == 1 or n == 5 or n == 9:
    print('Figura 1: Vermelho superior esquerdo, Amarelo superior direito , Verde inferior direito, Azul inferior esquerdo')
else:
    if n == 2 or n == 6 or n == 10:
        print('Figura 2: Azul superior esquerdo , Vermelho superior direito, Amarelo inferior direito, Azul inferior esquerdo')
    else:    
        if n == 3 or n == 7:
            print('Figura 3: Verde superior esquerdo, Azul superior direito, Amarelo inferior esquerdo, Vermelho inferior Direito')
        else:    
            if n == 4 or n == 8:
                print('Figura 4: Amarelo superior esquerdo, Verde superior direito, Amarelo superior esquerdo, Vermelho inferior esquerdo')
                
          