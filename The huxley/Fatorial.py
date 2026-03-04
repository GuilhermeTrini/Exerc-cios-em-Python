n = int(input())
n1 = n
fatorial = n
if n >= 0:
    for i in range (n - 1):
        n1 -= 1
        fatorial *= n1
    print(fatorial)