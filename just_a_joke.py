
import os
import time
import random
import sys
import platform
from datetime import datetime

# ==========================================
#          NEXUS TERMINAL V.1
# ==========================================

R = "\033[91m"
G = "\033[92m"
Y = "\033[93m"
B = "\033[94m"
P = "\033[95m"
C = "\033[96m"
W = "\033[97m"
RESET = "\033[0m"
BOLD = "\033[1m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def slow_print(text, delay=0.02):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def loading(text):
    print(f"\n{C}{text}{RESET}")
    for i in range(31):
        percent = int(i / 30 * 100)
        bar = "█" * i + "░" * (30-i)
        print(f"\r{G}[{bar}] {percent}%{RESET}", end="", flush=True)
        time.sleep(0.035)
    print("\n")

def banner():
    print(C + BOLD + r"""
 _   _ _______  __  __ _   _ ____
| \ | | ____\ \/ / | | | / ___|
|  \| |  _|  \  /  | | | \___ \
| |\  | |___ /  \  | |_| |___) |
|_| \_|_____/_/\_\  \___/|____/

       N E X U S   T E R M I N A L
              VERSION 1.0
""" + RESET)

def line():
    print(P + "═" * 55 + RESET)

# ==========================================
#             SYSTEM INFORMATION
# ==========================================

def system_info():
    clear()
    banner()
    line()

    print(Y + "\n      INFORMATIONS DU SYSTEME\n" + RESET)

    print(f"{G}[+] Système : {W}{platform.system()}")
    print(f"{G}[+] Version : {W}{platform.version()}")
    print(f"{G}[+] Machine : {W}{platform.machine()}")
    print(f"{G}[+] Python : {W}{platform.python_version()}")
    print(f"{G}[+] Date : {W}{datetime.now()}")
    
    line()
    input("\nAppuie sur Entrée pour revenir...")

# ==========================================
#              RANDOM GENERATOR
# ==========================================

def random_generator():
    clear()
    banner()

    print(Y + "\n       GENERATEUR ALEATOIRE\n" + RESET)

    try:
        minimum = int(input("Nombre minimum : "))
        maximum = int(input("Nombre maximum : "))
        quantite = int(input("Combien de nombres ? "))

        if minimum > maximum or quantite <= 0:
            print(R + "Valeurs incorrectes !" + RESET)
        else:
            loading("Génération en cours...")

            for i in range(quantite):
                nombre = random.randint(minimum, maximum)
                print(f"{C}[{i+1}] {G}{nombre}{RESET}")
                time.sleep(0.1)

    except ValueError:
        print(R + "Erreur : entre un nombre valide." + RESET)

    input("\nAppuie sur Entrée pour continuer...")

# ==========================================
#               CALCULATOR
# ==========================================

def calculator():
    clear()
    banner()

    print(Y + "\n          CALCULATRICE\n" + RESET)

    try:
        a = float(input("Premier nombre : "))
        operation = input("Opération (+ - * / **): ")
        b = float(input("Deuxième nombre : "))

        if operation == "+":
            result = a + b
        elif operation == "-":
            result = a - b
        elif operation == "*":
            result = a * b
        elif operation == "/":
            if b == 0:
                print(R + "Division par zéro impossible !" + RESET)
                input("\nEntrée pour continuer...")
                return
            result = a / b
        elif operation == "**":
            result = a ** b
        else:
            print(R + "Opération inconnue !" + RESET)
            input("\nEntrée pour continuer...")
            return

        print(G + f"\nRésultat : {result}" + RESET)

    except ValueError:
        print(R + "Entrée invalide !" + RESET)

    input("\nAppuie sur Entrée pour continuer...")

# ==========================================
#                MINI GAME
# ==========================================

def guessing_game():
    clear()
    banner()

    print(Y + "\n       DEVINE LE NOMBRE\n" + RESET)

    secret = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("\nTon nombre (1-100) : "))
            attempts += 1

            if guess < secret:
                print(B + "Trop petit !" + RESET)

            elif guess > secret:
                print(R + "Trop grand !" + RESET)

            else:
                print(G + BOLD + "\nBRAVO ! TU AS GAGNE !" + RESET)
                print(f"Nombre d'essais : {attempts}")
                break

        except ValueError:
            print(R + "Entre un nombre valide !" + RESET)

    input("\nAppuie sur Entrée pour continuer...")

# ==========================================
#             PASSWORD GENERATOR
# ==========================================

def password_generator():
    clear()
    banner()

    print(Y + "\n       GENERATEUR DE MOT DE PASSE\n" + RESET)

    import string

    try:
        length = int(input("Longueur du mot de passe : "))

        if length < 1 or length > 500:
            print(R + "Longueur incorrecte !" + RESET)
        else:
            characters = string.ascii_letters
            characters += string.digits
            characters += "!@#$%^&*()-_=+"

            password = "".join(
                random.SystemRandom().choice(characters)
                for _ in range(length)
            )

            print(G + "\nMot de passe généré :" + RESET)
            print(BOLD + C + password + RESET)

    except ValueError:
        print(R + "Entre une longueur valide !" + RESET)

    input("\nAppuie sur Entrée pour continuer...")

# ==========================================
#              TERMINAL EFFECT
# ==========================================

def matrix_effect():
    clear()
    print(G + BOLD + "\n      MATRIX MODE ACTIVÉ\n" + RESET)

    symbols = "01ABCDEFGHIJKLMNOPQRSTUVWXYZ#$%&"

    try:
        for _ in range(150):
            row = "".join(
                random.choice(symbols)
                for _ in range(65)
            )
            print(G + row + RESET)
            time.sleep(0.035)

    except KeyboardInterrupt:
        print("\n" + Y + "Effet arrêté." + RESET)

    input("\nAppuie sur Entrée pour continuer...")

# ==========================================
#                 ABOUT
# ==========================================

def about():
    clear()
    banner()
    line()

    print(P + """
    NEXUS TERMINAL
    ----------------------------

    Version       : 1.0
    Langage       : Python
    Créateur      : YOU
    Type          : Multi-tool
    Interface     : Terminal
    Modules       : 7

    Merci d'utiliser NEXUS !
    """ + RESET)

    line()
    input("\nEntrée pour revenir...")



# ==========================================
#             NEXUS CHESS ENGINE
# ==========================================



def chess_game():



    pieces = {
        "r": "♜",
        "n": "♞",
        "b": "♝",
        "q": "♛",
        "k": "♚",
        "p": "♟",
        "R": "♖",
        "N": "♘",
        "B": "♗",
        "Q": "♕",
        "K": "♔",
        "P": "♙"
    }

    def draw_board():

        clear()
        print(C + BOLD + """
  _   _ _______  __  __ _   _ ____
 | \\ | | ____\\ \\/ / | | | / ___|
 |  \\| |  _|  \\  /  | | | \\___ \\
 | |\\  | |___ /  \\  | |_| |___) |
 |_| \\_|_____/_/\\_\\  \\___/|____/

            NEXUS CHESS
""" + RESET)

        print(Y + "       A  B  C  D  E  F  G  H" + RESET)
        print(P + "     ╔═════════════════════════╗" + RESET)

        for row in range(7, -1, -1):

            print(Y + f"  {row+1}  " + RESET + P + "║" + RESET, end=" ")

            for col in range(8):

                square = chess.square(col, row)
                piece = board.piece_at(square)

                if piece:
                    symbol = pieces[piece.symbol()]
                else:
                    symbol = "·"

                if (row + col) % 2 == 0:
                    color = W
                else:
                    color = C

                print(color + symbol + RESET, end="  ")

            print(P + "║" + RESET + Y + f" {row+1}" + RESET)

        print(P + "     ╚═════════════════════════╝" + RESET)
        print(Y + "       A  B  C  D  E  F  G  H" + RESET)

        if board.turn == chess.WHITE:
            print(G + "\n   TOUR : BLANCS ♔" + RESET)
        else:
            print(R + "\n   TOUR : NOIRS ♚" + RESET)

        if board.is_check():
            print(R + BOLD + "\n   ATTENTION : ECHEC !" + RESET)

    def show_history():

        print(C + "\n===== HISTORIQUE DES COUPS =====" + RESET)

        history = board.move_stack

        if not history:
            print("Aucun coup joué.")
            return

        temporary_board = chess.Board()

        for index, move in enumerate(history):

            notation = temporary_board.san(move)

            if index % 2 == 0:
                print(f"{index//2 + 1}. Blancs : {notation}")
            else:
                print(f"   Noirs : {notation}")

            temporary_board.push(move)

    def save_game():

        try:
            game = chess.pgn.Game()
            node = game

            temporary_board = chess.Board()

            for move in board.move_stack:
                node = node.add_variation(move)
                temporary_board.push(move)

            with open("nexus_chess.pgn", "w", encoding="utf-8") as file:
                exporter = chess.pgn.StringExporter(
                    headers=True,
                    variations=True,
                    comments=True
                )
                file.write(game.accept(exporter))

            print(G + "\nPartie sauvegardée !" + RESET)

        except OSError as error:
            print(R + f"Erreur de sauvegarde : {error}" + RESET)

    while not board.is_game_over(claim_draw=True):

        draw_board()

        print(C + """
   COMMANDES :
   - e2e4 : jouer un déplacement
   - history : historique
   - undo : annuler le dernier coup
   - save : sauvegarder la partie
   - resign : abandonner
   - quit : quitter le jeu
""" + RESET)

        move_input = input(Y + "\nNEXUS CHESS >> " + RESET).strip()

        if move_input.lower() == "history":
            show_history()
            input("\nEntrée pour continuer...")
            continue

        elif move_input.lower() == "undo":

            if board.move_stack:
                board.pop()
                print(G + "Dernier coup annulé !" + RESET)
            else:
                print(R + "Aucun coup à annuler." + RESET)

            time.sleep(0.8)
            continue

        elif move_input.lower() == "save":
            save_game()
            input("\nEntrée pour continuer...")
            continue

        elif move_input.lower() == "resign":

            if board.turn == chess.WHITE:
                print(R + "Les blancs abandonnent !" + RESET)
                board_outcome = "Victoire des noirs"
            else:
                print(G + "Les noirs abandonnent !" + RESET)
                board_outcome = "Victoire des blancs"

            break

        elif move_input.lower() == "quit":
            return

        else:

            try:
                move = chess.Move.from_uci(move_input)

                if move not in board.legal_moves:
                    print(R + "Déplacement illégal !" + RESET)
                    time.sleep(1)
                    continue

                board.push(move)

            except ValueError:
                print(R + "Format incorrect ! Exemple : e2e4" + RESET)
                time.sleep(1)

    else:
        draw_board()

        print(P + BOLD + "\n===== FIN DE LA PARTIE =====" + RESET)

        if board.is_checkmate():
            if board.turn == chess.WHITE:
                print(R + "ECHEC ET MAT ! LES NOIRS GAGNENT !" + RESET)
            else:
                print(G + "ECHEC ET MAT ! LES BLANCS GAGNENT !" + RESET)

        elif board.is_stalemate():
            print(Y + "PAT ! MATCH NUL !" + RESET)

        elif board.is_insufficient_material():
            print(Y + "MATERIEL INSUFFISANT ! MATCH NUL !" + RESET)

        elif board.is_fivefold_repetition():
            print(Y + "REPETITION ! MATCH NUL !" + RESET)

        elif board.is_seventyfive_moves():
            print(Y + "REGLE DES 75 COUPS ! MATCH NUL !" + RESET)

        else:
            print(Y + "MATCH NUL !" + RESET)

        save_game()

    input("\nAppuie sur Entrée pour revenir à NEXUS...")

# ==========================================
#                 MAIN MENU
# ==========================================

def menu():
    while True:
        clear()
        banner()
        line()

        print(G + """
        [1] Informations système
        [2] Générateur aléatoire
        [3] Calculatrice
        [4] Jeu : Devine le nombre
        [5] Générateur de mot de passe
        [6] Effet Matrix
        [7] ECHECS ♟
        [8] À propos
        [0] Quitter
        """ + RESET)

        line()

        choice = input(Y + "\nNEXUS >> " + RESET)

        if choice == "1":
            system_info()

        elif choice == "2":
            random_generator()

        elif choice == "3":
            calculator()

        elif choice == "4":
            guessing_game()

        elif choice == "5":
            password_generator()

        elif choice == "6":
            matrix_effect()

        elif choice == "7":
            chess_game()

        elif choice == "8":
            about()

        elif choice == "0":
            loading("Fermeture de NEXUS...")
            print(G + "À bientôt !" + RESET)
            sys.exit()

        else:
            print(R + "Commande inconnue !" + RESET)
            time.sleep(1)

# ==========================================
#                  START
# ==========================================

if __name__ == "__main__":
    try:
        loading("Initialisation de NEXUS...")
        menu()

    except KeyboardInterrupt:
        print("\n\n" + R + "Programme interrompu." + RESET)



