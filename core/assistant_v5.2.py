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
import psutil
import hashlib
from cryptography.fernet import Fernet
import speech_recognition as sr

# ---------------- CONFIGURATION ----------------
MEMOIRE_FILE = "memoire.json"
KEY_FILE = "key.key"
locale.setlocale(locale.LC_TIME, "fr_FR.UTF-8")

# ---------------- CHIFFREMENT ----------------
if not os.path.exists(KEY_FILE):
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as kf:
        kf.write(key)
else:
    with open(KEY_FILE, "rb") as kf:
        key = kf.read()
fernet = Fernet(key)

# ---------------- MÉMOIRE ----------------
def charger_memoire():
    if not os.path.exists(MEMOIRE_FILE):
        return {"taches": []}
    with open(MEMOIRE_FILE, "rb") as f:
        try:
            data_encrypted = f.read()
            data_bytes = fernet.decrypt(data_encrypted)
            return json.loads(data_bytes)
        except:
            print("⚠️ Mémoire corrompue ou clé invalide !")
            return {"taches": []}

def sauvegarder_memoire():
    with open(MEMOIRE_FILE, "wb") as f:
        json_bytes = json.dumps(memoire, ensure_ascii=False, indent=2).encode()
        f.write(fernet.encrypt(json_bytes))

memoire = charger_memoire()

# ---------------- INTÉGRITÉ SCRIPT ----------------
def verifier_integrite():
    with open(__file__, "rb") as f:
        contenu = f.read()
    hash_script = hashlib.sha256(contenu).hexdigest()
    print("Hash SHA256 du script :", hash_script)
    return hash_script

verifier_integrite()

# ---------------- VOIX ----------------
def nettoyer_pour_voix(texte):
    """Supprime les emojis pour la synthèse vocale"""
    return re.sub(r'[\U00010000-\U0010FFFF]', '', texte)

def parler(texte):
    texte_texte = nettoyer_pour_voix(texte)
    print("Stella:", texte)
    if texte_texte.strip():
        os.system(
            f'powershell -Command "Add-Type -AssemblyName System.Speech; '
            f'$speak = New-Object System.Speech.Synthesis.SpeechSynthesizer; '
            f'$speak.Speak(\\"{texte_texte}\\");"'
        )

# ---------------- MICRO ----------------
recognizer = sr.Recognizer()
def ecouter_micro():
    try:
        with sr.Microphone() as source:
            print("🎤 Stella écoute...")
            audio = recognizer.listen(source)
        texte = recognizer.recognize_google(audio, language="fr-FR")
        print("Toi (voix):", texte)
        return texte.lower()
    except:
        return ""

# ---------------- CONVERSATION ----------------
def dire_bonjour():
    salutations = ["Bonjour ! Comment vas-tu aujourd'hui ? 😄",
                   "Salut ! Ravi de te parler 😄",
                   "Coucou ! Comment ça va ?"]
    parler(random.choice(salutations))

def dire_merci():
    reponses = ["Avec plaisir ! 😊", "De rien ! 😄", "Tout le plaisir est pour moi !"]
    parler(random.choice(reponses))

# ---------------- HEURE / DATE ----------------
def donner_heure():
    heure = datetime.datetime.now().strftime("%H:%M")
    parler(f"Il est {heure} 🕒")

def donner_date():
    date = datetime.datetime.now().strftime("%A %d %B %Y")
    parler(f"Aujourd'hui, nous sommes {date} 📅")

# ---------------- OUVERTURE APPLICATIONS ----------------
def calculatrice():
    parler("J'ouvre la calculatrice...")
    if platform.system() == "Windows": os.system("calc")
    elif platform.system() == "Darwin": os.system("open -a Calculator")
    elif platform.system() == "Linux": os.system("gnome-calculator &")

def ouvrir_chrome():
    parler("J'ouvre Chrome...")
    if platform.system() == "Windows": os.system("start chrome")
    elif platform.system() == "Darwin": os.system("open -a 'Google Chrome'")
    elif platform.system() == "Linux": os.system("google-chrome &")

# ---------------- OUVERTURE SITES ----------------
sites = {
    "youtube": "https://www.youtube.com",
    "amazon": "https://www.amazon.fr",
    "fnac": "https://www.fnac.com",
    "google": "https://www.google.com",
    "netflix": "https://www.netflix.com",
    "wikipedia": "https://www.wikipedia.org",
}

def ouvrir_site(site):
    url = sites.get(site.lower(), f"https://www.{site}.com")
    parler(f"J'ouvre {site} 🌐")
    webbrowser.open(url)

# ---------------- MESSAGES / MAILS ----------------
def envoyer_whatsapp(numero=None, message=""):
    if numero: url = f"https://web.whatsapp.com/send?phone={numero}&text={message}"
    else: url = "https://web.whatsapp.com"
    parler("Ouverture de WhatsApp Web")
    webbrowser.open(url)

def envoyer_instagram(username=None, message=""):
    if username: url = f"https://www.instagram.com/direct/new/?username={username}"
    else: url = "https://www.instagram.com/direct/inbox/"
    parler("Ouverture d'Instagram Direct")
    webbrowser.open(url)

def ouvrir_gmail():
    parler("Ouverture de Gmail")
    webbrowser.open("https://mail.google.com")

# ---------------- VPN ----------------
def lancer_vpn():
    parler("Lancement du VPN...")
    if platform.system() == "Windows": os.system("start openvpn --config monvpn.ovpn")
    elif platform.system() == "Darwin": os.system("open -a 'Tunnelblick'")
    else: parler("VPN non configuré pour ce système.")

# ---------------- SCAN MALWARE ----------------
liste_suspecte = ["cmd.exe", "powershell.exe"]
alerte_affichee = set()

def scan_processus():
    for proc in psutil.process_iter(['name']):
        nom = proc.info['name'].lower()
        if nom in liste_suspecte and nom not in alerte_affichee:
            parler(f"⚠️ Processus suspect détecté : {proc.info['name']}")
            alerte_affichee.add(nom)

def scan_dossier(dossier):
    extensions_suspectes = [".exe", ".bat", ".cmd", ".vbs", ".ps1"]
    parler("Scan du dossier en cours...")
    for root, dirs, files in os.walk(dossier):
        for file in files:
            if any(file.lower().endswith(ext) for ext in extensions_suspectes):
                parler(f"⚠️ Fichier potentiellement dangereux : {file}")
    parler("Scan terminé.")

# ---------------- TODO / RAPPEL ----------------
def ajouter_tache(tache, rappel_heure=None):
    memoire["taches"].append({"tache": tache, "faite": False,
                              "rappel": rappel_heure.strftime("%H:%M") if rappel_heure else None})
    sauvegarder_memoire()
    msg = f"Tâche ajoutée ✅ : {tache}"
    if rappel_heure: msg += f" ⏰ Rappel à {rappel_heure.strftime('%H:%M')}"
    parler(msg)

def voir_taches():
    if not memoire["taches"]:
        parler("Aucune tâche.")
        return
    parler("Voici tes tâches :")
    for i, t in enumerate(memoire["taches"], 1):
        statut = "✅" if t["faite"] else "❌"
        rappel = f" ⏰ {t['rappel']}" if t["rappel"] else ""
        print(f"{i}. {t['tache']} [{statut}]{rappel}")

def set_rappel(tache, delay):
    rappel_heure = datetime.datetime.now() + datetime.timedelta(seconds=delay)
    def rappel(): time.sleep(delay); parler(f"⏰ Rappel : {tache} (prévu à {rappel_heure.strftime('%H:%M')})")
    thread = threading.Thread(target=rappel)
    thread.daemon = True
    thread.start()

def detect_tache(phrase):
    phrase_norm = ''.join(c for c in unicodedata.normalize('NFD', phrase)
                          if unicodedata.category(c) != 'Mn')
    match = re.search(r'(rappelle[- ]?moi|note|ajoute) (.*)', phrase_norm)
    if match:
        tache = re.sub(r'\b(stp|svp)\b','', match.group(2)).strip()
        match_delay = re.search(r'dans (\d+)\s*(sec|min|minutes)', tache)
        if match_delay:
            valeur = int(match_delay.group(1))
            unite = match_delay.group(2)
            delay = valeur*60 if "min" in unite else valeur
            rappel_heure = datetime.datetime.now() + datetime.timedelta(seconds=delay)
            tache = re.sub(r'dans \d+\s*(sec|min|minutes)','', tache).strip()
            ajouter_tache(tache, rappel_heure)
            set_rappel(tache, delay)
        else: ajouter_tache(tache)
        return True
    return False

# ---------------- BOUCLE PRINCIPALE ----------------
parler("Bonjour. Je suis Stella. Je suis prête.")

while True:
    # Ecoute micro et clavier en parallèle
    user_input = ecouter_micro()
    if not user_input.strip():
        user_input = input("Toi: ").lower()

    if "quitter" in user_input: parler("Au revoir 😄"); break
    if any(s in user_input for s in ["bonjour","salut","coucou"]): dire_bonjour(); continue
    if detect_tache(user_input): continue
    scan_processus()

    # COMMANDES
    if "heure" in user_input: donner_heure()
    elif "date" in user_input: donner_date()
    elif "merci" in user_input: dire_merci()
    elif "calculatrice" in user_input: calculatrice()
    elif "chrome" in user_input: ouvrir_chrome()
    elif "taches" in user_input: voir_taches()
    elif "ouvre" in user_input:
        match = re.search(r"ouvre (.*)", user_input)
        if match: ouvrir_site(match.group(1).strip())
    elif "vpn" in user_input: lancer_vpn()
    elif "scan" in user_input: scan_dossier("C:/")
    elif "whatsapp" in user_input:
        match = re.search(r'message (.*) vers (\+?\d+)', user_input)
        if match: envoyer_whatsapp(match.group(2).strip(), match.group(1).strip())
        else: envoyer_whatsapp()
    elif "instagram" in user_input:
        match = re.search(r'envoyer à (\w+) (.*)', user_input)
        if match: envoyer_instagram(match.group(1).strip(), match.group(2).strip())
        else: envoyer_instagram()
    elif "gmail" in user_input or "mail" in user_input: ouvrir_gmail()
    else: parler("Je ne suis pas sûre de comprendre 😅")