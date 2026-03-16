import datetime
import locale
locale.setlocale(locale.LC_TIME, "fr_FR")
print("Bonjour! Je suis Stella_v1 ton assistante !")
while True:
    commande = input("En quoi puis-je t'aider aujourd'hui ?").lower()
    if commande == "rdv":
        print("Voici les rendez-vous pour aujourd'hui:")
    elif commande == "mails":
        print("Voici les derniers mails reçus:")
    elif commande == "bonjour":
        print("Comment te sens-tu ?")
    elif commande == "heure":
        heure = datetime.datetime.now().strftime("%H:%M")
        print("Il est actuellement:", heure)
    elif commande == "date":
        date = datetime.datetime.now().strftime("%A/%B/%Y")
        print("Nous sommes le ", date)
    elif "merci"in commande:
        print("Avec plaisir!")
    elif commande == "quitter":
        print("Au revoir !")
        break
    else:
        print("Je ne comprends pas")