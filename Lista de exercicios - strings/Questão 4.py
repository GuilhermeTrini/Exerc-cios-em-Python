string = input()
caractere = input()
index = 0
V = []
for letter in string:
    if letter == caractere:
        V.append(index)
    index += 1
print(V)
print(len(string) + 1)