import speech_recognition as sr
import pyttsx3
import threading
import datetime
import locale
import random

locale.setlocale(locale.LC_TIME, "fr_FR.UTF-8")

# ---------------- VOIX ----------------
engine = pyttsx3.init()
engine.setProperty("rate", 160)  # vitesse de parole

def parler(texte):
    print(f"Stella: {texte}")
    engine.say(texte)
    engine.runAndWait()

def ecouter():
    r = sr.Recognizer()
    while True:

        with sr.Microphone() as source:
            print("🎤 Parle...")
            audio = r.listen(source)

        try:
            texte = r.recognize_google(audio, language="fr-FR")
            print("Toi :", texte)

            texte = texte.lower()

            if "bonjour" in texte:
                parler("Bonjour, comment vas-tu ?")

            elif "heure" in texte:
                import datetime
                heure = datetime.datetime.now().strftime("%H:%M")
                parler(f"Il est {heure}")

            elif "youtube" in texte:
                import webbrowser
                parler("J'ouvre Youtube")
                webbrowser.open("https://youtube.com")

            elif "quitter" in texte:
                parler("Au revoir")
                break
        except sr.UnknownValueError:
            parler("Je n'ai pas compris 😅")
            return ""
        except sr.RequestError:
            parler("Problème de connexion au service de reconnaissance vocale")
            return ""

# ---------------- FONCTIONS ----------------
def dire_bonjour():
    salutations = ["Bonjour ! Comment vas-tu ?", "Salut ! Ravi de te parler 😄", "Coucou !"]
    parler(random.choice(salutations))

def donner_heure():
    heure = datetime.datetime.now().strftime("%H:%M")
    parler(f"Il est {heure} 🕒")

def donner_date():
    date = datetime.datetime.now().strftime("%A %d %B %Y")
    parler(f"Aujourd'hui, nous sommes {date} 📅")

# ---------------- BOUCLE VOCALE ----------------
parler("Bonjour ! Je suis Stella, ton assistante vocale 😄")

while True:
    commande = ecouter()
    if "quitter" in commande or "stop" in commande:
        parler("Au revoir ! Passe une excellente journée 😄")
        break
    elif any(s in commande for s in ["bonjour","salut","coucou"]):
        dire_bonjour()
    elif "heure" in commande:
        donner_heure()
    elif "date" in commande:
        donner_date()
    else:
        parler("Je ne suis pas sûre de comprendre 😅")