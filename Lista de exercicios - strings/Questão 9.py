str1 = input()
str2 = input()
for i in str1:
    for c in str2:
        if i == c:
            print(i, end = '')