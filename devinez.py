print("bienvenu au jeux devinez le nombre")
print("je pense à un nombre entre 1 et 100. pouvez-vous deviner ce que c'est")

nombre_secret = 9

guess = None
tentative = 0

while guess != nombre_secret:
    guess = int(input("entrez votre estimation : "))
    tentative += 1
    if guess < nombre_secret:
        print("votre estimation est trop basse. Réessayez.")
    elif guess > nombre_secret:
        print("votre estimation est trop élevée. Réessayez.")
    else:
        print(f"🎉 Félicitations ! Vous avez deviné le numéro correctement en {tentative} tentatives !")

