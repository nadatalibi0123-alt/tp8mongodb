from pymongo import MongoClient
from datetime import datetime


client = MongoClient("mongodb://localhost:27017/")
db = client["ecommerceDB"]
produits = db["produits"]
commandes = db["commandes"]

def creer_commande():
    client_nom = input("Client:")
    prod_nom = input("Produit:")
    prix = float(input("Prix:"))
    qte = int(input("Quantité:"))
    statut= input("Statut[en cours/livrée]:") or"en cours"

    document = {
        "client":client_nom,
        "produits":[{"nom": prod_nom,"prix": prix,"quantite": qte}],
        "date_commande":datetime.now(),
        "statut":statut,
        "montant_total": round(prix * qte, 2)
    }
    commandes.insert_one(document)
    print("OK:commande ajoutée.")

def afficher_produits():
    for p in produits.find({}):
      print(p)


def commandes_par_client():
    nom = input("Nom du client:")
    for c in commandes.find({"client":nom}):
        print(c)


def commandes_livrees():
    for c in commandes.find({"statut": "livrée"}):
        print(c)


def maj_produit():
    nom = input("Nom du produit:")
    nv_prix  = input("Nouveau prix (laisser vide si non):")
    nv_stock = input("Nouveau stock (laisser vide si non):")
    upd = {}
    if nv_prix != "": upd["prix"]  = float(nv_prix)
    if nv_stock != "": upd["stock"] = int(nv_stock)
    if upd:
        produits.update_one({"nom": nom},{"$set": upd})
        print("OK:produit mis à jour.")
    else:
        print("Rien à mettre à jour.")


def ajouter_disponible():
    produits.update_many({}, {"$set": {"disponible": True}})
    print("OK: champ 'disponible' ajouté.")


def supprimer_commande():
    nom = input("Client:")
    prod = input("Produit:")
    res = commandes.delete_one({"client": nom, "produits.nom": prod})
    print("Supprimées:", res.deleted_count)

def supprimer_commandes_client():
    nom = input("Client: ")
    res = commandes.delete_many({"client": nom})
    print("Supprimées:", res.deleted_count)


def commandes_triees():
    for c in commandes.find({}).sort("date_commande", -1):
        print(c)

def produits_disponibles():
    for p in produits.find({"disponible": True}):
        print(p)


def menu():
    while True:
        print("\n=== MENU SIMPLE ===")
        print("1. Ajouter une commande")
        print("2. Afficher tous les produits")
        print("3. Rechercher commandes par client")
        print("4. Commandes livrées")
        print("5. Mettre à jour un produit")
        print("6. Supprimer une commande (client+produit)")
        print("7. Supprimer toutes les commandes d’un client")
        print("8. Trier les commandes par date")
        print("9. Afficher produits disponibles")
        print("10. Ajouter 'disponible=true' aux produits")
        print("0. Quitter")
        ch = input("Choix: ").strip()

        if ch == "1":  creer_commande()
        elif ch == "2": afficher_produits()
        elif ch == "3": commandes_par_client()
        elif ch == "4": commandes_livrees()
        elif ch == "5": maj_produit()
        elif ch == "6": supprimer_commande()
        elif ch == "7": supprimer_commandes_client()
        elif ch == "8": commandes_triees()
        elif ch == "9": produits_disponibles()
        elif ch == "10": ajouter_disponible()
        elif ch == "0":  print("byby."); break
        else: print("Choix invalide.")

if __name__ == "__main__":
    menu()