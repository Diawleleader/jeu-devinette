import random

DEBUG = False   # True = mode test (affiche le secret), False = vrai jeu

secret = random.randint(1, 10)
if DEBUG:
    print("(test) le secret est", secret)

essai = 0
proposition = 0
while proposition != secret:
    try:
        proposition = int(input("Votre proposition : "))
        if proposition < 1 or proposition > 10:
            print("Entrez un nombre entre 1 et 10")
        else:
            essai = essai + 1
            if proposition < secret:
                print("Trop petit")
            elif proposition > secret:
                print("Trop grand")
    except ValueError:
        print("Veuillez saisir un nombre")

if essai == 1:
    print("Bravo, vous avez gagné en 1 essai !")
else:
    print(f"Bravo, vous avez gagné en {essai} essais !")