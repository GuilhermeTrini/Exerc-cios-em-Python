pokebolas = int(input())
rattata = int(input())
eevee = int(input())
pikachu = int(input())
bulbasaur = int(input())
squirtle = int(input())
charmander = int(input())

rattataballs = 1
eeveeballs = 5
pikachuballs = 10
bulbasaurballs = 25
squirtleballs = 50
charmanderballs = 100

if pokebolas < rattata:
    rattata_cap = pokebolas
    resto = 0
elif pokebolas >= rattata:
    rattata_cap = rattata
    resto = pokebolas - rattata
else:
    rattata_cap = 0
if resto >= 5:
    if (resto - eevee*eeveeballs) >= 0:
        eevee_cap = eevee
        resto = resto - (eevee*eeveeballs)
    elif (resto - eevee*eeveeballs) < 0:
        eevee_cap = resto//5
        resto = resto%5
else:
    eevee_cap = 0
if resto >= 10:
    if (resto - pikachu*pikachuballs) >= 0:
        pikachu_cap = pikachu
        resto = resto - (pikachu*pikachuballs)
    elif (resto - pikachu*pikachuballs) < 0:
        pikachu_cap = resto//10
        resto = resto%10
else:
    pikachu_cap = 0
if resto >= 25:
    if (resto - bulbasaur*bulbasaurballs) >= 0:
        bulbasaur_cap = bulbasaur
        resto = resto - (bulbasaur*bulbasaurballs)
    elif (resto - bulbasaur*bulbasaurballs) < 0:
        bulbasaur_cap = resto//25
        resto = resto%25
else:
    bulbasaur_cap = 0
if resto >= 50:
    if (resto - squirtle*squirtleballs) >= 0:
        squirtle_cap = squirtle
        resto = resto - (squirtle*squirtleballs)
    elif (resto - squirtle*squirtleballs) < 0:
        squirtle_cap = resto // 50
        resto = resto%50
else:
    squirtle_cap = 0
if resto >= 100:
    if (resto - charmander*charmanderballs) >= 0:
        charmander_cap = charmander
        resto = resto - (charmander*charmanderballs)
    elif (resto - charmander*charmanderballs) < 0:
        charmander_cap = resto //100
        resto = resto%100
else:
    charmander_cap = 0
    
print(resto)
print(f'Rattata {rattata_cap}')
print(f'Eevee {eevee_cap}')
print(f'Pikachu {pikachu_cap}')
print(f'Bulbasaur {bulbasaur_cap}')
print(f'Squirtle {squirtle_cap}')
print(f'Charmander {charmander_cap}')