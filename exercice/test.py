# test.py
# Petit programme de test pour l'exercice de gestion de versions (GitHub Desktop).
# Auteur : Amine Si Ammour
# Il calcule la moyenne d'une liste de notes et l'affiche.
# Modification (branche1) : ajout de la fonction afficher_mention().


def calculer_moyenne(notes):
    """Retourne la moyenne d'une liste de notes (0 si la liste est vide)."""
    if len(notes) == 0:
        return 0
    return sum(notes) / len(notes)


def afficher_mention(moyenne):
    """Retourne une petite mention selon la moyenne obtenue."""
    if moyenne >= 90:
        return "Excellent travail!"
    elif moyenne >= 75:
        return "Très bien, continue comme ça."
    elif moyenne >= 60:
        return "Réussi, mais il y a place à l'amélioration."
    else:
        return "Échec, il faut retravailler la matière."


def main():
    print("Bonjour! Ceci est mon fichier de test pour l'exercice Git.")

    notes = [78, 85, 92, 70]
    moyenne = calculer_moyenne(notes)

    print("Notes :", notes)
    print(f"Moyenne : {moyenne:.1f}")
    print("Mention :", afficher_mention(moyenne))


if __name__ == "__main__":
    main()
