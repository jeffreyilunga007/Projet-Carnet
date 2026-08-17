
from fonctions import ajouter_tache, ajouter_tache_existante, voir_taches, rechercher_tache, modifier_tache, supprimer_tache

while True:

    print("________CARNET________")
    print()

    print("1. Ajouter une nouvelle tâche")
    print("2. Ajouter une tâche à une date existante")
    print("3. Voir les tâches d'une date")
    print("4. Rechercher une tâche par titre")
    print("5. Modifier une tâche")
    print("6. Supprimer une tâche")
    print("7. Quitter")
    print()

    try:
        choix = int(input("Votre choix : "))
        if choix < 1 or choix > 7:
            print("Veuillez entrer un choix valide.")
        elif choix == 1:
            ajouter_tache()
        elif choix == 2:
            ajouter_tache_existante()
        elif choix == 3:
            voir_taches()
        elif choix == 4:
            rechercher_tache()
        elif choix == 5:
            modifier_tache()
        elif choix == 6:
            supprimer_tache()
        elif choix == 7:
            print("Quitter")
            break

    except :
        print("Veuillez entrer un choix valide.")
