import datetime
import locale
import webbrowser
import os
import platform
import random
import threading
import time
import re
import json
import unicodedata

MEMOIRE_FILE = "memoire.json"

locale.setlocale(locale.LC_TIME, "fr_FR.UTF-8")

print("Bonjour ! Je suis Stella_v5, ton assistante personnelle 😄")

# --- Mémoire persistante ---
def charger_memoire():
    try:
        with open(MEMOIRE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {"taches": []}

def sauvegarder_memoire():
    with open(MEMOIRE_FILE, "w", encoding="utf-8") as f:
        json.dump(memoire, f, ensure_ascii=False, indent=2)

memoire = charger_memoire()

# --- Fonctions principales ---
def dire_bonjour():
    salutations = [
        "Bonjour ! Comment vas-tu aujourd'hui ?",
        "Salut ! Ravi de te parler 😄",
        "Coucou ! Comment ça va ?"
    ]
    print("Stella:", random.choice(salutations))

def donner_heure():
    heure = datetime.datetime.now().strftime("%H:%M")
    print(f"Stella: Il est actuellement {heure} 🕒")

def donner_date():
    date = datetime.datetime.now().strftime("%A %d %B %Y")
    print(f"Stella: Aujourd'hui, nous sommes {date} 📅")

def dire_merci():
    reponses = [
        "Avec plaisir ! 😊",
        "De rien ! 😄",
        "Tout le plaisir est pour moi !"
    ]
    print("Stella:", random.choice(reponses))

def mails():
    print("Stella: J'ouvre Gmail pour toi...")
    webbrowser.open("https://mail.google.com")

def rdv():
    print("Stella: J'ouvre Google Agenda pour toi...")
    webbrowser.open("https://calendar.google.com")

def calculatrice():
    print("Stella: J'ouvre la calculatrice pour toi...")
    if platform.system() == "Windows":
        os.system("calc")
    elif platform.system() == "Darwin":
        os.system("open -a Calculator")
    elif platform.system() == "Linux":
        os.system("gnome-calculator &")
    else:
        print("Stella: Je ne peux pas ouvrir la calculatrice sur ton système.")

def ouvrir_chrome():
    print("Stella: J'ouvre Google Chrome...")
    if platform.system() == "Windows":
        os.system("start chrome")
    elif platform.system() == "Darwin":
        os.system("open -a 'Google Chrome'")
    elif platform.system() == "Linux":
        os.system("google-chrome &")
    else:
        print("Stella: Je ne peux pas ouvrir Chrome sur ton système.")

# --- To-Do avec rappel et mémoire ---
def ajouter_tache(tache, rappel_heure=None):

    memoire["taches"].append({
        "tache": tache,
        "faite": False,
        "rappel": rappel_heure.strftime("%H:%M") if rappel_heure else None
    })

    sauvegarder_memoire()

    if rappel_heure:
        print(f"Stella: Tâche ajoutée ✅ : {tache} ⏰ Rappel prévu à {rappel_heure.strftime('%H:%M')}")
    else:
        print(f"Stella: Tâche ajoutée ✅ : {tache}")

def voir_taches():
    if not memoire["taches"]:
        print("Stella: Tu n'as aucune tâche pour le moment.")
        return
    print("Stella: Voici tes tâches :")
    for i, t in enumerate(memoire["taches"], 1):
        statut = "✅" if t["faite"] else "❌"
        rappel_txt = f" ⏰ Rappel prévu à {t['rappel']}" if t['rappel'] else ""
        print(f"{i}. {t['tache']} [{statut}]{rappel_txt}")

def marquer_tache(index):
    if 0 <= index < len(memoire["taches"]):
        memoire["taches"][index]["faite"] = True
        sauvegarder_memoire()
        print(f"Stella: Tâche marquée comme faite ✅ : {memoire['taches'][index]['tache']}")
    else:
        print("Stella: Numéro de tâche invalide.")

def supprimer_tache(index):
    if 0 <= index < len(memoire["taches"]):
        tache = memoire["taches"].pop(index)
        sauvegarder_memoire()
        print(f"Stella: Tâche supprimée 🗑️ : {tache['tache']}")
    else:
        print("Stella: Numéro de tâche invalide.")

# --- Rappel/minuteur ---
def set_rappel(tache, delay_seconds):
    rappel_heure = datetime.datetime.now() + datetime.timedelta(seconds=delay_seconds)
    for t in memoire["taches"]:
        if t["tache"] == tache and t["rappel"] is None:
            t["rappel"] = rappel_heure.strftime("%H:%M")
            sauvegarder_memoire()
            break

    def rappel():
        time.sleep(delay_seconds)
        print(f"\nStella: ⏰ Rappel : {tache} (prévu à {rappel_heure.strftime('%H:%M')})")
    thread = threading.Thread(target=rappel)
    thread.daemon = True
    thread.start()

# --- Détection flexible des rappels ---
def detect_tache(phrase):
    # enlever accents
    phrase_norm = ''.join(c for c in unicodedata.normalize('NFD', phrase)
                          if unicodedata.category(c) != 'Mn')
    # chercher mots de rappel
    match = re.search(r'(rappelle[- ]?moi|note|ajoute|n oublie pas|faire|mettre) (.*)', phrase_norm)
    if match:
        tache_part = match.group(2).strip()

        # --- NETTOYAGE COMPLET ---
        tache_nettoyee = re.sub(r'\b(stp|svp)\b', '', tache_part)  # enlever stp/svp
        tache_nettoyee = tache_nettoyee.strip(" ,.!")  # enlever ponctuation finale

        # délai
        match_delay = re.search(r'dans (\d+)\s*(sec|min|minutes|secondes)', tache_nettoyee)
        if match_delay:
            valeur = int(match_delay.group(1))
            unite = match_delay.group(2)
            delay = valeur * 60 if unite in ["min", "minutes"] else valeur

            # calculer l'heure du rappel maintenant
            rappel_heure = datetime.datetime.now() + datetime.timedelta(seconds=delay)

            # retirer le texte du délai de la tâche
            tache_nettoyee = re.sub(r'dans \d+\s*(sec|min|minutes|secondes)', '', tache_nettoyee).strip(" ,.!")

            # passer l'heure du rappel à ajouter_tache
            ajouter_tache(tache_nettoyee, rappel_heure)

            # lancer le thread du rappel
            set_rappel(tache_nettoyee, delay)
        else:
            ajouter_tache(tache_nettoyee)
        return tache_nettoyee
    return None

# --- Boucle principale ---
print("\nTu peux taper 'quitter' pour terminer la conversation.\n")

while True:
    user_input = input("Toi: ").lower()
    if "quitter" in user_input or "exit" in user_input:
        print("Stella: Au revoir ! Passe une excellente journée 😄")
        break

    # --- Salutation ---
    if any(s in user_input for s in ["bonjour","salut","coucou","hey"]):
        dire_bonjour()
        for s in ["bonjour","salut","coucou","hey"]:
            user_input = user_input.replace(s,"").strip()

    # --- Détection tâche/rappel ---
    tache = detect_tache(user_input)
    if tache:
        continue

    # --- Détection intents simples ---
    if "heure" in user_input:
        donner_heure()
    elif "date" in user_input or "jour" in user_input:
        donner_date()
    elif "merci" in user_input:
        dire_merci()
    elif "mail" in user_input or "gmail" in user_input:
        mails()
    elif "rdv" in user_input or "agenda" in user_input:
        rdv()
    elif "calculatrice" in user_input or "calcul" in user_input:
        calculatrice()
    elif "chrome" in user_input or "navigateur" in user_input:
        ouvrir_chrome()
    elif "tâches" in user_input or "to do" in user_input:
        voir_taches()
    else:
        print("Stella: Je ne suis pas sûre de comprendre, peux-tu reformuler ? 😅")