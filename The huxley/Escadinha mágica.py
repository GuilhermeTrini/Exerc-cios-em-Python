n = int(input())
m = 0
for i in range (n):
    m += 1
    for i in range(m):
        if m == i + 1:
            print(f'{i + 1}')
        else:
            print(f'{i + 1}', end=' ')    