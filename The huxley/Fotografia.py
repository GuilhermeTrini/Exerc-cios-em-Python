psnr = int(input())
enquadramento = str(input())
exposicao = str(input())

if 80 <= psnr <= 90:
    if enquadramento == 'bom' or enquadramento == 'excelente':
        if exposicao == 'bem exposta':
            print('para imprimir')
        elif exposicao == 'subexposta' or exposicao == 'superesposta':
            print('boa')
    else:
        print('marromeno')
elif 50 <= psnr <= 80:
    if enquadramento == 'excelente' and exposicao == 'bem exposta':
        print('boa')
    else:
        print('marromeno')
elif psnr < 50:
    if enquadramento == 'excelente' and exposicao == 'bem exposta':
        print('marromeno')
    else:
        print('lixo')