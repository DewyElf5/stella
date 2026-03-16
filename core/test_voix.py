import speech_recognition as sr
import datetime
import webbrowser
import os

# ----------- VOIX -----------

def parler(texte):
    print("Stella :", texte)

    texte = texte.replace("'", "")  # supprime les apostrophes

    os.system(
        f'powershell -Command "Add-Type -AssemblyName System.Speech; '
        f'$speak = New-Object System.Speech.Synthesis.SpeechSynthesizer; '
        f'$speak.Speak(\\"{texte}\\");"'
    )

# ----------- MICRO -----------

r = sr.Recognizer()

parler("Bonjour, je suis Stella. Je tecoute.")

while True:

    with sr.Microphone() as source:
        print("🎤 Parle...")
        audio = r.listen(source)

    try:
        texte = r.recognize_google(audio, language="fr-FR").lower()

        print("Toi :", texte)

        if "bonjour" in texte:
            parler("Bonjour comment vas tu")

        elif "heure" in texte:
            heure = datetime.datetime.now().strftime("%H:%M")
            parler(f"Il est {heure}")

        elif "youtube" in texte:
            parler("J ouvre youtube")
            webbrowser.open("https://youtube.com")

        elif "google" in texte:
            parler("J ouvre google")
            webbrowser.open("https://google.com")

        elif "amazon" in texte:
            parler("J ouvre amazon")
            webbrowser.open("https://amazon.fr")

        elif "fnac" in texte:
            parler("J ouvre la fnac")
            webbrowser.open("https://fnac.com")

        elif "quitter" in texte:
            parler("Au revoir")
            break

        else:
            parler("Je ne comprends pas encore")

    except:
        print("Je n'ai pas compris")