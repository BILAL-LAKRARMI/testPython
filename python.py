#ex1
def demander_age():
    try:
        age = int(input("Veuillez entrer votre âge : "))
        print(f"Votre âge est {age} ans.")
    except ValueError:
        print("Erreur : L'entrée n'est pas un nombre entier.")
#ex2
def division_securisee():
    try:
        num1 = float(input("Entrez le premier nombre : "))
        num2 = float(input("Entrez le deuxième nombre : "))
        result = num1 / num2
        print(f"Le résultat de la division est : {result}")
    except ValueError:
        print("Erreur : Entrée invalide. Veuillez entrer des nombres.")
    except ZeroDivisionError:
        print("Erreur : Division par zéro impossible.")
#ex3
def acces_element_liste():
    liste = [10, 20, 30, 40, 50]
    try:
        index = int(input("Entrez l'index de l'élément à afficher (0 à 4) : "))
        print(f"L'élément à l'index {index} est : {liste[index]}")
    except ValueError:
        print("Erreur : Veuillez entrer un nombre entier.")
    except IndexError:
        print("Erreur : Index hors de portée.")
#ex4
import math

def racine_carre(nombre):
    if nombre < 0:
        raise ValueError("Erreur : Le nombre est négatif, racine carrée impossible.")
    return math.sqrt(nombre)

try:
    num = float(input("Entrez un nombre pour calculer sa racine carrée : "))
    print(f"La racine carrée de {num} est : {racine_carre(num)}")
except ValueError as e:
    print(e)
#ex5
def lire_fichier():
    try:
        with open("exemple.txt", "r") as fichier:
            contenu = fichier.read()
            print(contenu)
    except FileNotFoundError:
        print("Erreur : Le fichier exemple.txt n'existe pas.")
#ex6
def verifier_email():
    email = input("Entrez une adresse e-mail : ")
    if "@" not in email:
        raise ValueError("Erreur : L'adresse e-mail doit contenir le caractère '@'.")
    print("Adresse e-mail valide.")

try:
    verifier_email()
except ValueError as e:
    print(e)
#ex7
def lire_fichier_ligne_par_ligne():
    try:
        with open("notes.txt", "r") as fichier:
            for ligne in fichier:
                print(ligne.strip())
    except FileNotFoundError:
        print("Erreur : Le fichier notes.txt est introuvable.")
#ex8
def ajouter_ligne_fichier():
    phrase = input("Entrez une phrase à ajouter au fichier journal.txt : ")
    try:
        with open("journal.txt", "a") as fichier:
            fichier.write(phrase + "\n")
        print("La phrase a été ajoutée avec succès.")
    except IOError:
        print("Erreur : Impossible d'écrire dans le fichier journal.txt.")
#ex9
def copier_contenu_fichier():
    try:
        with open("source.txt", "r") as source_fichier:
            contenu = source_fichier.read()
        
        with open("copie.txt", "w") as copie_fichier:
            copie_fichier.write(contenu)
        print("Le contenu a été copié avec succès dans copie.txt.")
    except FileNotFoundError:
        print("Erreur : Le fichier source.txt est introuvable.")
    except IOError:
        print("Erreur : Un problème est survenu lors de la lecture ou de l'écriture du fichier.")
#ex10
def supprimer_lignes_avec_mot():
    try:
        with open("log.txt", "r") as log_fichier:
            lignes = log_fichier.readlines()
        
        with open("log_nettoye.txt", "w") as log_nettoye_fichier:
            for ligne in lignes:
                if "erreur" not in ligne:
                    log_nettoye_fichier.write(ligne)
        print("Les lignes contenant le mot 'erreur' ont été supprimées.")
    except FileNotFoundError:
        print("Erreur : Le fichier log.txt est introuvable.")
    except IOError:
        print("Erreur : Un problème est survenu lors de la lecture ou de l'écriture du fichier.")









