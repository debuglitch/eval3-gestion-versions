# test.py
# Petit programme de test pour l'exercice de gestion de versions (GitHub Desktop).
# Auteur : Amine Si Ammour
# Il calcule la moyenne d'une liste de notes et l'affiche.


def calculer_moyenne(notes):
    """Retourne la moyenne d'une liste de notes (0 si la liste est vide)."""
    if len(notes) == 0:
        return 0
    return sum(notes) / len(notes)


def main():
    print("Bonjour! Ceci est mon fichier de test pour l'exercice Git.")

    notes = [78, 85, 92, 70]
    moyenne = calculer_moyenne(notes)

    print("Notes :", notes)
    print(f"Moyenne : {moyenne:.1f}")


if __name__ == "__main__":
    main()
