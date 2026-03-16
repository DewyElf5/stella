import datetime
import locale
import webbrowser
import os
import platform

locale.setlocale(locale.LC_TIME, "fr_FR.UTF-8")

print("Bonjour ! Je suis Stella_v2 ton assistante personnelle !😄")

# --- Fonctions principales ---
def dire_bonjour():
    print("Bonjour! Comment te sens-tu ?")

def donner_heure():
    heure = datetime.datetime.now().strftime("%H:%M")
    print(f"Il est actuellement: {heure}🕒")

def donner_date():
    date = datetime.datetime.now().strftime("%A %d %B %Y")
    print(f"Nous sommes {date}📅")

def dire_merci():
    print("Avec plaisir!😊")

def mails():
    print("J'ouvre Gmail pour toi...")
    webbrowser.open("https://mail.google.com")

def rdv():
    print("J'ouvre Google Agenda pour toi...")
    webbrowser.open("https://calendar.google.com")

def calculatrice():
    print("J'ouvre la calculatrice pour toi...")
    if platform.system() == "Windows":
        os.system("calc")
    else:
        print("Je ne peux pas ouvrir la calculatrice sur ton système.")

def ouvrir_chrome():
    print("J'ouvre Google Chrome...")
    if platform.system() == "Windows":
        os.system("start chrome")
    else:
        print("Je ne peux pas ouvrir Chrome sur ton système.")

# --- Dictionnaire de mots-clés ---
mots_cles = {}

# Salutations
for mot in ["bonjour", "salut", "coucou", "hey"]:
    mots_cles[mot] = dire_bonjour

# Heure
for mot in ["heure", "quelle heure", "temps"]:
    mots_cles[mot] = donner_heure

# Date
for mot in ["date", "jour", "quelle date", "aujourd'hui"]:
    mots_cles[mot] = donner_date

# Merci
for mot in ["merci", "thanks", "thank you"]:
    mots_cles[mot] = dire_merci

# Mails
for mot in ["mail", "mails", "gmail"]:
    mots_cles[mot] = mails

# Rendez-vous
for mot in ["rdv", "rendez-vous", "agenda"]:
    mots_cles[mot] = rdv

# Calculatrice
for mot in ["calculatrice", "calcul", "math"]:
    mots_cles[mot] = calculatrice

# Chrome
for mot in ["chrome", "navigateur", "google"]:
    mots_cles[mot] = ouvrir_chrome

# --- ordre de priorité pour éviter que les mots généraux prennent le dessus ---
ordre_priorite = [
    ["rdv", "rendez-vous", "agenda"],
    ["mail", "mails", "gmail"],
    ["calculatrice", "calcul", "math"],
    ["chrome", "navigateur", "google"],
    ["bonjour", "salut", "coucou", "hey"],
    ["heure", "quelle heure", "temps"],
    ["date", "jour", "aujourd'hui", "quelle date"],
    ["merci", "thanks", "thank you"]
]

# --- Boucle principale ---
while True:
    commande_utilisateur = input("\nEn quoi puis-je t'aider aujourd'hui ? ").lower()

    if "quitter" in commande_utilisateur or "exit" in commande_utilisateur:
        print("Au revoir ! Passe une excellente journée 😄")
        break

    trouve = False  # reset pour chaque commande

    # Parcours par ordre de priorité
    for groupe in ordre_priorite:
        for mot in groupe:
            if mot in commande_utilisateur:
                mots_cles[mot]()  # exécute la fonction exactement une fois
                trouve = True
                break  # sort de la boucle interne
        if trouve:
            break  # sort de la boucle externe

    if not trouve:
        print("Désolée, je n'ai pas compris. 😅 Essaie avec d'autres mots.")