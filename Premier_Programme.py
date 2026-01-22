# Jour 1
nom = "Bruno"
age = 15

print("nom :", nom)
print("age :", age)

ville ="Ouagadougou"
pays ="Burkina Faso"
print("ville:", ville)
print("pays:", pays)

metier= "etudiant"
print("metier:", metier)

print("je m'appelle ",nom ,"j'ai " ,age, "ans et je suis",metier)

print("mon nom est ",nom)
print("je vis a" ,ville, "au",pays,".")
print("j'ai ",age, "ans et je suis", metier,".")

# Jour 2

x = 15
y = 4
print(x + y)
print(x - y)
print(x * y)
print(x / y)
print(x // y)
print(x % y)
 
anne_actuelle = 2025
print("je suis ne en",(anne_actuelle - age))

prix = 500
reduction = 15
print("le prix final est de",(prix - (prix * reduction / 100)))

prix_final = (prix - (prix * reduction / 100))
print(f"le prix final est de {prix_final} FCFA.")

# Jour 3 les conditions en python

if age >= 18:
    print("tu es majeur")
else :
    print("tu es mineur")

nombre = 200
if nombre > 0:
    print("Le nombre est positif")
elif nombre < 0:
    print("Le nombre est negatif")
else :
    print("Le nombre est zero")

a = 20
b = 20
if a == b:
    print("Les nombres sont egaux")
else :
    print("Les nombres sont differents")

    #Jour 4 les boucles

i = 1

for i in range(1,21):
    print(i)


i = 10
while i >= 1 :
    print(i)
    i = i-1

s = 0
for i in range(1,101):
    s = s+i
print(f"la somme est {s}")

#Jour 5 les listes

nom = ["Bruno","Odilon","Mario"]
print("Le premier element est",nom[0])
nom[1] ="Odilonn"
print("l'element N'2 devient",nom[1])
nom.append("Ange")
print("l'ellement N'4 ajouter est",nom[3])
print("Toute la liste est:")
for personnes in nom:
    print(personnes)

nombres = [2,5,9,0,4,8,3,8,9,4,3,6,5,7,3,6,0,8,8,4,5,7,6]
print("la longueur de ls liste est:",len(nombres))
for nombre in nombres:
    print(nombre)

sommes = 0
for total in nombres:
    sommes= sommes + total
print("la sommes des nombres =",sommes)

for i in range(5):
    print("Bonjour")

#Jour 5 les fonction

def dire_bonjour():
    print("Bonjour Bruno")
dire_bonjour()

def Bonjour():
    print("Bonjour tout le monde" )
Bonjour()

nom = "Adriane"
def saluer(nom):
    print("Bonjour",nom)
saluer(nom)

def statu_age(age):
    if age >= 18:
        return "majeur"
    else:
        return "mineur"
resultat = statu_age(18)
print(resultat)
