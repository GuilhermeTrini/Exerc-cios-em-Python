string1 = input()
string2 = input()
string1 = string1.replace(' ', '').lower()
string2 = string2.replace(' ', '').lower()
if len(string1) == len(string2):
    string1 = sorted(string1)
    string2 = sorted(string2)
if string1 == string2:
    print('As duas strings são anagramas.')