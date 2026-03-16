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

print("Bonjour ! Je suis Stella_v6, ton assistante personnelle 😄")

# ---------------- MEMOIRE ----------------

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

# ---------------- CONVERSATION ----------------

def dire_bonjour():
    salutations = [
        "Bonjour ! Comment vas-tu aujourd'hui ?",
        "Salut ! Ravi de te parler 😄",
        "Coucou ! Comment ça va ?"
    ]
    print("Stella:", random.choice(salutations))

def dire_merci():
    reponses = [
        "Avec plaisir ! 😊",
        "De rien ! 😄",
        "Tout le plaisir est pour moi !"
    ]
    print("Stella:", random.choice(reponses))

# ---------------- HEURE / DATE ----------------

def donner_heure():
    heure = datetime.datetime.now().strftime("%H:%M")
    print(f"Stella: Il est {heure} 🕒")

def donner_date():
    date = datetime.datetime.now().strftime("%A %d %B %Y")
    print(f"Stella: Nous sommes {date} 📅")

# ---------------- OUVERTURE APPLICATIONS ----------------

def calculatrice():
    print("Stella: J'ouvre la calculatrice...")
    if platform.system() == "Windows":
        os.system("calc")

def ouvrir_chrome():
    print("Stella: J'ouvre Chrome...")
    if platform.system() == "Windows":
        os.system("start chrome")

# ---------------- OUVERTURE SITES ----------------

sites = {
    "youtube": "https://www.youtube.com",
    "amazon": "https://www.amazon.fr",
    "fnac": "https://www.fnac.com",
    "google": "https://www.google.com",
    "netflix": "https://www.netflix.com",
    "wikipedia": "https://www.wikipedia.org"
}

def ouvrir_site(site):

    if site in sites:
        print(f"Stella: J'ouvre {site} 🌐")
        webbrowser.open(sites[site])

    else:
        url = f"https://www.{site}.com"
        print(f"Stella: J'essaie d'ouvrir {site} 🌐")
        webbrowser.open(url)

# ---------------- SCAN MALWARE SIMPLE ----------------

def scan_dossier(dossier):

    extensions_suspectes = [".exe",".bat",".cmd",".vbs",".ps1"]

    print("Stella: Scan du dossier en cours...")

    for root, dirs, files in os.walk(dossier):

        for file in files:

            for ext in extensions_suspectes:

                if file.lower().endswith(ext):

                    print("⚠️ Fichier potentiellement dangereux :", file)

    print("Stella: Scan terminé.")

# ---------------- TODO LIST ----------------

def ajouter_tache(tache, rappel_heure=None):

    memoire["taches"].append({
        "tache": tache,
        "faite": False,
        "rappel": rappel_heure.strftime("%H:%M") if rappel_heure else None
    })

    sauvegarder_memoire()

    if rappel_heure:
        print(f"Stella: Tâche ajoutée ✅ : {tache} ⏰ Rappel à {rappel_heure.strftime('%H:%M')}")
    else:
        print(f"Stella: Tâche ajoutée ✅ : {tache}")

def voir_taches():

    if not memoire["taches"]:
        print("Stella: Aucune tâche.")
        return

    print("Stella: Voici tes tâches :")

    for i, t in enumerate(memoire["taches"],1):

        statut = "✅" if t["faite"] else "❌"

        rappel = f" ⏰ {t['rappel']}" if t["rappel"] else ""

        print(f"{i}. {t['tache']} [{statut}]{rappel}")

# ---------------- RAPPEL ----------------

def set_rappel(tache, delay):

    rappel_heure = datetime.datetime.now() + datetime.timedelta(seconds=delay)

    def rappel():

        time.sleep(delay)

        print(f"\nStella: ⏰ Rappel : {tache}")

    thread = threading.Thread(target=rappel)

    thread.daemon = True

    thread.start()

# ---------------- DETECTION TACHE ----------------

def detect_tache(phrase):

    phrase_norm = ''.join(c for c in unicodedata.normalize('NFD', phrase)
                          if unicodedata.category(c) != 'Mn')

    match = re.search(r'(rappelle[- ]?moi|note|ajoute) (.*)', phrase_norm)

    if match:

        tache = match.group(2)

        tache = re.sub(r'\b(stp|svp)\b','',tache)

        match_delay = re.search(r'dans (\d+)\s*(sec|min|minutes)',tache)

        if match_delay:

            valeur = int(match_delay.group(1))

            unite = match_delay.group(2)

            delay = valeur*60 if "min" in unite else valeur

            rappel_heure = datetime.datetime.now() + datetime.timedelta(seconds=delay)

            tache = re.sub(r'dans \d+\s*(sec|min|minutes)','',tache).strip()

            ajouter_tache(tache,rappel_heure)

            set_rappel(tache,delay)

        else:

            ajouter_tache(tache)

        return True

    return False

# ---------------- BOUCLE PRINCIPALE ----------------

print("\nTape 'quitter' pour arrêter Stella\n")

while True:

    user_input = input("Toi: ").lower()

    if "quitter" in user_input:

        print("Stella: Au revoir 😄")

        break

    if any(s in user_input for s in ["bonjour","salut","coucou"]):

        dire_bonjour()

        continue

    if detect_tache(user_input):

        continue

    if "heure" in user_input:

        donner_heure()

    elif "date" in user_input:

        donner_date()

    elif "merci" in user_input:

        dire_merci()

    elif "calculatrice" in user_input:

        calculatrice()

    elif "chrome" in user_input:

        ouvrir_chrome()

    elif "taches" in user_input:

        voir_taches()

    elif "ouvre" in user_input:

        match = re.search(r"ouvre (.*)",user_input)

        if match:

            site = match.group(1).strip()

            ouvrir_site(site)

    elif "scan" in user_input:

        scan_dossier("C:/")

    else:

        print("Stella: Je ne suis pas sûre de comprendre 😅")