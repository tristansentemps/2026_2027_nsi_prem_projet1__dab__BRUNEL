
import os
import random
import time
import json
import math
import string
from datetime import datetime

# ============================================================
#                 MEGA PYTHON TERMINAL
#                    CODE GENERATOR
# ============================================================

OUTPUT = "mega_terminal.py"

COLORS = {
    "red": "\033[91m",
    "green": "\033[92m",
    "yellow": "\033[93m",
    "blue": "\033[94m",
    "purple": "\033[95m",
    "cyan": "\033[96m",
    "white": "\033[97m",
    "reset": "\033[0m",
    "bold": "\033[1m"
}

def generate_header():
    return '''# ============================================================
#                    MEGA TERMINAL
#                     VERSION 10.0
# ============================================================

import os
import sys
import time
import random
import math
import json
import string
from datetime import datetime

'''

def generate_database():
    lines = []
    lines.append("# ============================================================")
    lines.append("#                    DATABASE")
    lines.append("# ============================================================")
    lines.append("DATABASE = [")

    categories = [
        "PYTHON", "GAMING", "SCIENCE", "TECHNOLOGY",
        "MATHS", "COMPUTER", "PROGRAMMING", "GENERAL"
    ]

    for i in range(1, 1001):
        category = categories[i % len(categories)]
        entry = (
            f'    {{"id": {i}, '
            f'"name": "ELEMENT_{i:04d}", '
            f'"category": "{category}", '
            f'"value": {random.randint(1, 99999)}}},'
        )
        lines.append(entry)

    lines.append("]")
    lines.append("")
    return "\n".join(lines)

def generate_functions():
    return r'''
# ============================================================
#                    TERMINAL FUNCTIONS
# ============================================================

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
PURPLE = "\033[95m"
CYAN = "\033[96m"
WHITE = "\033[97m"
RESET = "\033[0m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def wait():
    input("\nAppuie sur ENTREE pour continuer...")

def title():
    print(CYAN + r"""
 __  __ _____ ____   _  _
|  \/  | ____/ ___| | || |
| |\/| |  _| \___ \ | || |_
| |  | | |___ ___) ||__   _|
|_|  |_|_____|____/    |_|

       M E G A   T E R M I N A L
              VERSION 10.0
""" + RESET)

def loading(message):
    print(YELLOW + message + RESET)
    for i in range(30):
        bar = "█" * (i + 1)
        empty = "░" * (29 - i)
        print(f"\r[{bar}{empty}] {(i+1)*100//30}%", end="")
        time.sleep(0.025)
    print()

def show_database():
    clear()
    title()
    print(CYAN + "DATABASE EXPLORER" + RESET)

    for entry in DATABASE[:50]:
        print(
            GREEN + str(entry["id"]) + RESET,
            entry["name"],
            entry["category"],
            entry["value"]
        )

    print("\n1000 éléments disponibles.")
    wait()

def search_database():
    clear()
    title()

    query = input("Recherche : ").upper()
    results = []

    for entry in DATABASE:
        if query in entry["name"] or query in entry["category"]:
            results.append(entry)

    print(GREEN + f"\n{len(results)} résultat(s)." + RESET)

    for entry in results[:100]:
        print(entry)

    wait()

def statistics():
    clear()
    title()

    total = len(DATABASE)
    values = [entry["value"] for entry in DATABASE]

    print("TOTAL :", total)
    print("MINIMUM :", min(values))
    print("MAXIMUM :", max(values))
    print("MOYENNE :", sum(values) / len(values))

    wait()

def calculator():
    clear()
    title()

    print("CALCULATRICE SCIENTIFIQUE")
    print("Opérations : + - * / ** sqrt sin cos tan log")

    try:
        a = float(input("Premier nombre : "))
        op = input("Opération : ")
        
        if op in ["sqrt", "sin", "cos", "tan", "log"]:
            if op == "sqrt":
                result = math.sqrt(a)
            elif op == "sin":
                result = math.sin(math.radians(a))
            elif op == "cos":
                result = math.cos(math.radians(a))
            elif op == "tan":
                result = math.tan(math.radians(a))
            else:
                result = math.log10(a)
        else:
            b = float(input("Deuxième nombre : "))

            if op == "+":
                result = a + b
            elif op == "-":
                result = a - b
            elif op == "*":
                result = a * b
            elif op == "/":
                result = a / b
            elif op == "**":
                result = a ** b
            else:
                print("Opération inconnue.")
                wait()
                return

        print(GREEN + "RESULTAT :", result, RESET)

    except (ValueError, ZeroDivisionError, OverflowError) as error:
        print(RED + "Erreur :", error, RESET)

    wait()

def password_generator():
    clear()
    title()

    try:
        length = int(input("Longueur : "))

        if not 1 <= length <= 500:
            print("Longueur invalide.")
            wait()
            return

        alphabet = string.ascii_letters + string.digits + "!@#$%&*"
        password = "".join(
            random.SystemRandom().choice(alphabet)
            for _ in range(length)
        )

        print(GREEN + "\nMot de passe :", password, RESET)

    except ValueError:
        print("Nombre invalide.")

    wait()

def number_game():
    clear()
    title()

    secret = random.randint(1, 1000)
    attempts = 0

    print("DEVINE LE NOMBRE ENTRE 1 ET 1000")

    while True:
        try:
            number = int(input("> "))
            attempts += 1

            if number < secret:
                print("PLUS GRAND !")
            elif number > secret:
                print("PLUS PETIT !")
            else:
                print(GREEN + "GAGNE !" + RESET)
                print("Essais :", attempts)
                break

        except ValueError:
            print("Entre un nombre.")

    wait()

def random_generator():
    clear()
    title()

    try:
        minimum = int(input("Minimum : "))
        maximum = int(input("Maximum : "))
        count = int(input("Quantité : "))

        if minimum > maximum or not 1 <= count <= 10000:
            print("Paramètres invalides.")
        else:
            for i in range(count):
                print(i + 1, ":", random.randint(minimum, maximum))

    except ValueError:
        print("Erreur de saisie.")

    wait()

def notes():
    clear()
    title()

    filename = "mega_notes.json"

    try:
        if os.path.exists(filename):
            with open(filename, "r", encoding="utf-8") as file:
                data = json.load(file)
        else:
            data = []

        print("1. Ajouter une note")
        print("2. Lire les notes")
        choice = input("> ")

        if choice == "1":
            note = input("Nouvelle note : ")
            data.append({
                "date": str(datetime.now()),
                "content": note
            })

            with open(filename, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)

            print(GREEN + "Note sauvegardée !" + RESET)

        elif choice == "2":
            for item in data:
                print(item["date"], "-", item["content"])

    except (OSError, json.JSONDecodeError) as error:
        print("Erreur :", error)

    wait()

def matrix():
    clear()
    title()

    chars = "0123456789ABCDEF"

    try:
        for _ in range(100):
            print(GREEN + "".join(
                random.choice(chars) for _ in range(80)
            ) + RESET)
            time.sleep(0.04)

    except KeyboardInterrupt:
        print("Animation arrêtée.")

    wait()

def clock():
    clear()
    title()

    print("HORLOGE")
    print("Date :", datetime.now().strftime("%d/%m/%Y"))
    print("Heure :", datetime.now().strftime("%H:%M:%S"))

    wait()

def menu():
    while True:
        clear()
        title()

        print(PURPLE + "=" * 55 + RESET)
        print(GREEN + """
        [1] Explorer la base de données
        [2] Rechercher un élément
        [3] Statistiques
        [4] Calculatrice scientifique
        [5] Générateur de mots de passe
        [6] Jeu du nombre mystère
        [7] Générateur aléatoire
        [8] Gestionnaire de notes
        [9] Animation Matrix
        [10] Horloge
        [0] Quitter
        """ + RESET)

        choice = input(CYAN + "MEGA >> " + RESET)

        actions = {
            "1": show_database,
            "2": search_database,
            "3": statistics,
            "4": calculator,
            "5": password_generator,
            "6": number_game,
            "7": random_generator,
            "8": notes,
            "9": matrix,
            "10": clock
        }

        if choice == "0":
            print("Fermeture...")
            break

        action = actions.get(choice)

        if action:
            action()
        else:
            print(RED + "Commande inconnue !" + RESET)
            time.sleep(1)

if __name__ == "__main__":
    try:
        loading("INITIALISATION DU SYSTEME...")
        menu()
    except KeyboardInterrupt:
        print("\nArrêt du programme.")
'''

def generate_footer():
    lines = [
        "",
        "# ============================================================",
        "#                   END OF MEGA TERMINAL",
        "# ============================================================"
    ]

    for i in range(1, 51):
        lines.append(f"# SYSTEM MODULE {i:03d} INITIALIZED")

    return "\n".join(lines)

def main():
    print("========================================")
    print("       MEGA TERMINAL GENERATOR")
    print("========================================")

    print("\nCréation du programme...")
    time.sleep(0.5)

    content = (
        generate_header()
        + generate_database()
        + generate_functions()
        + generate_footer()
    )

    with open(OUTPUT, "w", encoding="utf-8") as file:
        file.write(content)

    line_count = len(content.splitlines())

    print("\nFICHIER CREE :", OUTPUT)
    print("NOMBRE DE LIGNES :", line_count)
    print("BASE DE DONNEES : 1000 ELEMENTS")
    print("STATUT : SUCCES")

    if line_count >= 1000:
        print("\nOBJECTIF DES 1000 LIGNES ATTEINT !")
    else:
        print("\nObjectif non atteint.")

if __name__ == "__main__":
    main()
