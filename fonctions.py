
import json



def demander_date():
    while True:
        date = input("Entrez la date (JJ/MM/AAAA) : ").strip()

        morceaux = date.split("/")

        if len(morceaux) != 3:
            print("Format invalide. Utilisez JJ/MM/AAAA.")
            continue

        jour, mois, annee = morceaux

        if len(jour) != 2 or len(mois) != 2 or len(annee) != 4:
            print("Format invalide. Utilisez JJ/MM/AAAA.")
            continue

        if not (jour.isdigit() and mois.isdigit() and annee.isdigit()):
            print("La date doit contenir uniquement des chiffres.")
            continue

        break

    return date

def ajouter_tache():

    # erreur concernant le fichier json endommagé et le fichier introuvable
    try:
        with open("carnet.json", "r") as fichier:
            carnet = json.load(fichier)

    except FileNotFoundError:
        carnet = []

        with open("carnet.json", "w") as fichier:
            json.dump(carnet, fichier, indent=4)

    except json.JSONDecodeError:
        carnet = []

        with open("carnet.json", "w") as fichier:
            json.dump(carnet, fichier, indent=4)

    id_plus_grand = 0
    for ancienne_tache in carnet:
        if ancienne_tache["ID"] > id_plus_grand:
            id_plus_grand = ancienne_tache["ID"]
    id_plus_grand += 1

    # verifier la validite de la date
    date = demander_date()

    # verifier la validite du titre
    while True:
        titre = input("Entrez le titre : ")
        if titre.strip() != "":
            break
        print("Le titre ne peut pas être vide.")
    
    contenu = []

    while True:
        ligne = input("Entrez le contenu de la tâche (ou appuiez sur 'Enter'pour terminer) : ").strip()
        if ligne == "":
            if len(contenu) == 0:
                print("Le contenu de la tâche ne peut pas être vide.")
                continue
            break
        contenu.append(ligne)


    tache = {
        "ID": id_plus_grand,
        "Date": date,
        "Titre": titre,
        "Contenu": contenu
    }
    ####################################################
    # Affichage de la tache
    print("\n------ RÉCAPITULATIF DE LA TÂCHE ------")
    print(f"ID : {tache['ID']}")
    print(f"Date : {tache['Date']}")
    print(f"Titre : {tache['Titre']}")

    print("Contenu :")
    for ligne in tache["Contenu"]:
        print(f"- {ligne}")

    print("--------------------------------------")
    ####################################################



    carnet.append(tache)

    with open("carnet.json", "w") as fichier:
        json.dump(carnet, fichier, indent=4)


        



def ajouter_tache_existante():
    with open("carnet.json", "r") as fichier:
       carnet = json.load(fichier) 

    date = demander_date()

    tache_trouvee = None
    for tache in carnet:
        if tache["Date"] == date:
            tache_trouvee = tache
            print("Date trouvée")
            break
    if tache_trouvee is None:
        print("Date non trouvée")
        return

    id_plus_grand = 0
    for ancienne_tache in carnet:
        if ancienne_tache["ID"] > id_plus_grand:
            id_plus_grand = ancienne_tache["ID"]
    id_plus_grand += 1
    
    while True:
        titre = input("Entrez le titre : ")
        if titre.strip() != "":
            break
        print("Le titre ne peut pas être vide.")

    contenu = []
    while True:
        ligne = input("Entrez le contenu de la tâche (ou appuiez sur 'Enter'pour terminer) : ").strip()
        if ligne == "":
            if len(contenu) == 0:
                print("Le contenu de la tâche ne peut pas être vide.")
                continue
            break
        contenu.append(ligne)

    tache = {
        "ID": id_plus_grand,
        "Date": date,
        "Titre": titre,
        "Contenu": contenu
    }
    ####################################################
    # Affichage de la tache
    print("\n------ RÉCAPITULATIF DE LA TÂCHE ------")
    print(f"ID : {tache['ID']}")
    print(f"Date : {tache['Date']}")
    print(f"Titre : {tache['Titre']}")

    print("Contenu :")
    for ligne in tache["Contenu"]:
        print(f"- {ligne}")

    print("--------------------------------------")
    ####################################################

    carnet.append(tache)

    with open("carnet.json", "w") as fichier:
        json.dump(carnet, fichier, indent=4)
    print("Tâche ajoutée avec succès.")
    



def voir_taches():

    with open("carnet.json", "r") as fichier:
       carnet = json.load(fichier) 

    date = demander_date()

    tache_trouvee = None
    for tache in carnet:
        if tache["Date"] == date:
            tache_trouvee = tache
            print(f"\n------  TÂCHES DU {date} ------")
            print(f"ID : {tache['ID']}")
            print(f"Date : {tache['Date']}")
            print(f"Titre : {tache['Titre']}")
            print("Contenu :")
            for ligne in tache["Contenu"]:
                print(f"- {ligne}")
            print("--------------------------------------")
    if tache_trouvee is None:
        print("Aucune tâche trouvée à cette date.")
        return

def rechercher_tache():
    with open("carnet.json", "r") as fichier:
       carnet = json.load(fichier)

    while True:
        titre = input("Entrez le titre : ")
        if titre.strip() != "":
            break
        print("Le titre ne peut pas être vide.")

    
    tache_trouvee = None
    for tache in carnet:
        if tache["Titre"] == titre:
            tache_trouvee = tache
            print(f"\n------ RÉSULTATS POUR : '{titre}' ------")
            print(f"ID : {tache['ID']}")
            print(f"Date : {tache['Date']}")
            print(f"Titre : {tache['Titre']}")
            print("Contenu :")
            for ligne in tache["Contenu"]:
                print(f"- {ligne}")
            print("--------------------------------------")
    if tache_trouvee is None:
        print("Aucune tâche trouvée avec ce titre.")
        return
        
    
    print("Recherche terminée : voici les tâches correspondantes.")

def modifier_tache():
    with open("carnet.json", "r") as fichier:
       carnet = json.load(fichier)
    # afficher tout les id et le titre de tache sauf le contenu
    for tache in carnet:
        print(f"ID : {tache['ID']}")
        print(f"Titre : {tache['Titre']}")
    print("Modification d'une tâche")
    print()
    demande = input("Entrez l'ID de la tâche que vous voulez modifier : ")

    tache_trouvee = None
    for tache in carnet:
        if tache["ID"] == int(demande):
            tache_trouvee = tache
            # remplacer les nouveau titre ,date et contenu de l'anciens tache json
            break
        


    if tache_trouvee is None:
        print("Erreur : Aucune tâche trouvée avec cet ID.")
        return
    print("la tache existe")

    nouvelle_date = demander_date()
        
    while True:
        nouvelle_titre = input("Entrez le titre : ")
        if nouvelle_titre.strip() != "":
            break
        print("Le titre ne peut pas être vide.")
        
    nouveau_contenu = []
    while True:
        ligne = input("Entrez le contenu de la tâche (ou appuiez sur 'Enter'pour terminer) : ").strip()
        if ligne == "":
            if len(nouveau_contenu) == 0:
                print("Le contenu de la tâche ne peut pas être vide.")
                continue
            break
        nouveau_contenu.append(ligne)
    tache_trouvee["Date"] = nouvelle_date
    tache_trouvee["Titre"] = nouvelle_titre
    tache_trouvee["Contenu"] = nouveau_contenu
    # sauvegarder le nouveau carnet json
    with open("carnet.json", "w") as fichier:
        json.dump(carnet, fichier, indent=4)

    print("\n------ TÂCHE MODIFIÉE ------")
    print(f"ID : {tache_trouvee['ID']}")
    print(f"Date : {tache_trouvee['Date']}")
    print(f"Titre : {tache_trouvee['Titre']}")
    print("Contenu :")

    for ligne in tache_trouvee["Contenu"]:
        print(f"- {ligne}")

    print("----------------------------")
    print("Tâche modifiée avec succès.")
    

def supprimer_tache():
    with open("carnet.json", "r") as fichier:
       carnet = json.load(fichier)
    # afficher tout les id et le titre de tache sauf le contenu
    for tache in carnet:
        print(f"ID : {tache['ID']}")
        print(f"Titre : {tache['Titre']}")

    print("Suppression d'une tâche")
    print()

    demande = input("Entrez l'ID de la tâche que vous voulez supprimer : ")

    tache_trouvee = None
    for tache in carnet:
        if tache["ID"] == int(demande):
            tache_trouvee = tache
            
            break

    if tache_trouvee is None:
        print("Erreur : Aucune tâche trouvée avec cet ID.")
        return
    print("la tache existe")


    #supprimer tache
    carnet.remove(tache_trouvee)
    # sauvegarder le nouveau carnet json
    with open("carnet.json", "w") as fichier:
        json.dump(carnet, fichier, indent=4)

    print("Tâche supprimée avec succès.")
