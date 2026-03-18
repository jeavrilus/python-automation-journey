import csv
import os

FICHIER = "contacts.csv"


def initialiser_fichier():
    """Cree le fichier CSV avec les en-tetes s'il n'existe pas."""
    if not os.path.exists(FICHIER):
        with open(FICHIER, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["nom", "email", "telephone"])
        print(f"📁Fichier {FICHIER} créé avec succès.")


def ajouter_contact(nom, email, telephone):
    """Ajoute un nouveau contact dans le fichier CSV."""
    if not valider_email(email):  # ← 1. valider D'ABORD
        print("❌ Email invalide.")
        return  # ← stoppe si invalide

    with open(FICHIER, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([nom, email, telephone])  # ← 2. agir ENSUITE

    print(f"✅ Contact '{nom}' ajouté avec succès.")  # ← 3. confirmer


def afficher_contacts():
    """Affiche tous les contacts du fichier CSV."""
    with open(FICHIER, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        # contacts = list(reader)
        contacts = []
        for c in reader:
            if c["nom"].strip():
                contacts.append(c)
        # contacts = [c for c in reader if c['nom'].strip()] # Comprehension de liste

    if not contacts:
        print("📭 Aucun contact enregistré.")
        return

    print(f"\n{'NOM':<20} {'EMAIL':<30} {'TELEPHONE':<15}")
    print("-" * 65)
    for c in contacts:
        print(f"{c['nom']:<20} {c['email']:<30} {c['telephone']:<15}")


def rechercher_contact(nom):
    """Rechercher un contact par nom dans le fichier et l'afficher"""
    with open(FICHIER, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        contacts = [c for c in reader if c["nom"].strip()]

    for n in contacts:
        if n["nom"].lower() == nom.lower():
            print(
                f"Contact trouvé : \n{n['nom']:<20} {n['email']:<30} {n['telephone']:<15}"
            )
            break
    else:
        print(f"❌ Aucun contact trouvé avec le nom '{nom}'.")


def supprimer_contact(nom):
    with open(FICHIER, "r", encoding="utf-8") as f:
        contacts = list(csv.DictReader(f))

    # contacts_restants = []
    # for c in contacts:
    #     if c["nom"].lower() != nom.lower():
    #         contacts_restants.append(c)
    contacts_restants = [c for c in contacts if c["nom"].lower() != nom.lower()]

    if len(contacts_restants) == len(contacts):  # ← vérification
        print(f"❌ Aucun contact '{nom}' trouvé.")
        return  # ← stoppe la fonction ici

    with open(FICHIER, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["nom", "email", "telephone"])
        writer.writeheader()
        writer.writerows(contacts_restants)

    print(f"✅ Contact '{nom}' supprimé.")


def modifier_contact(nom):
    """Modifier un contact existant"""
    with open(FICHIER, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        contacts = [c for c in reader if c["nom"].strip()]

    trouve = False
    for c in contacts:
        if c["nom"].lower() == nom.lower():
            nouv_nom = input("Nouveau nom : ").strip()
            nouv_email = input("Nouveau email : ").strip()
            if not valider_email(nouv_email):  # ← 1. valider D'ABORD
                print("❌ Email invalide.")
                return  # ← stoppe si invalide
            nouv_tel = input("Nouveau téléphone : ").strip()

            c["nom"] = nouv_nom
            c["email"] = nouv_email
            c["telephone"] = nouv_tel
            trouve = True

    if not trouve:
        print(f"Contact '{nom}' introuvable.")
        return

    with open(FICHIER, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["nom", "email", "telephone"])
        writer.writeheader()
        writer.writerows(contacts)

    print(f"✅ Contact '{nom}' modifié avec succès.")


def valider_email(email):
    """Vérifier qu'un email contient @ et un . après le @"""
    if "@" in email:
        position_at = email.index("@")
        apres_at = email[position_at:]
        if "." in apres_at:
            return True  # ← @ présent ET . après @ → valide
    return False  # ← tous les autres cas → invalide


def trier_contacts():
    """Affiche les contacts triés par ordre alphabétique."""
    with open(FICHIER, "r", encoding="utf-8") as f:
        contacts = [c for c in csv.DictReader(f) if c["nom"].strip()]

    contacts_tries = sorted(contacts, key=lambda c: c["nom"].lower())

    print(f"\n{'NOM':<20} {'EMAIL':<30} {'TELEPHONE':<15}")
    print("-" * 65)
    for c in contacts_tries:
        print(f"{c['nom']:<20} {c['email']:<30} {c['telephone']:<15}")


def compter_contacts():
    """Affiche le nombre total de contacts enregistrés."""
    with open(FICHIER, "r", encoding="utf-8") as f:
        contacts = [c for c in csv.DictReader(f) if c["nom"].strip()]
    nb_contacts = len(contacts)
    print(f"Le dossier contient {nb_contacts} contacts.")


def menu():
    """Boucle principale du programme"""
    initialiser_fichier()
    while True:  # toujours vrai → tourne indéfiniment
        print("\n=== GESTIONNAIRE DE CONTACTS ===")
        print("1.  Ajouter un contact")
        print("2.  Afficher les contacts")
        print("3.  Rechercher un contact")
        print("4.  Supprimer un contact")
        print("5.  Modifier un contact")
        print("6.  Trier les contacts alphabétiquement")
        print("7.  Denombrer les contacts")
        print("8.  Quitter")

        choix = input("Ton choix : ").strip()

        if choix == "1":
            nom = input("Nom : ").strip()
            email = input("Email : ").strip()
            tel = input("Téléphone : ").strip()
            ajouter_contact(nom, email, tel)
        elif choix == "2":
            afficher_contacts()
        elif choix == "3":
            nom = input("Nom à rechercher : ").strip()
            rechercher_contact(nom)
        elif choix == "4":
            nom = input("Nom à supprimer : ").strip()
            supprimer_contact(nom)
        elif choix == "5":
            nom = input("Nom à modifier : ").strip()
            modifier_contact(nom)
        elif choix == "6":
            trier_contacts()
        elif choix == "7":
            compter_contacts()
        elif choix == "8":
            print("👋 À bientôt !")
            break  # ← seule façon de sortir
        else:
            print("❌ Choix invalide.")


if __name__ == "__main__":
    menu()
