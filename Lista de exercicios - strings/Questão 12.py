string1 = 'AATTGGAA'
string2 = 'TG'
for i in range(len(string2)):
    string1 = string1.replace(string2[i], '')
print(string1)