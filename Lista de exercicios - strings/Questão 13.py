string1 = 'AATTCGAA'
string2 = 'TG'
string3 = 'AC'
for i in range(len(string2)):
    string1 = string1.replace(string2[i], string3[i])
print(string1)