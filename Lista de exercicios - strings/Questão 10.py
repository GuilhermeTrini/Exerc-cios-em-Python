str1 = input()
str2 = input()
for i in (str1):
    if i not in (str2):
        letra1 = i
for c in str2:
    if c not in str1:
        letra2 = c
print(letra1 + letra2)