import tkinter as tk
import math

root = tk.Tk()
root.title("BUGATTI CHIRON SUPER SPORT 300+")
root.geometry("1100x650")
root.configure(bg="#07090e")

c = tk.Canvas(root, width=1100, height=650,
              bg="#07090e", highlightthickness=0)
c.pack()

ORANGE = "#ff7900"
DARK = "#10151d"

# Fond
c.create_oval(100, 400, 1000, 570,
              fill="#101722", outline="")
c.create_line(40, 510, 1060, 510,
              fill="#293545", width=2)

# Ombre
c.create_oval(140, 430, 980, 530,
              fill="#030407", outline="")

# Carrosserie principale
c.create_polygon(
    100, 410,
    120, 370,
    190, 350,
    260, 320,
    330, 250,
    410, 215,
    570, 210,
    680, 260,
    780, 315,
    910, 340,
    985, 385,
    1000, 425,
    950, 450,
    160, 450,
    105, 435,
    fill="#171d27",
    outline=ORANGE,
    width=3
)

# Partie basse orange
c.create_polygon(
    120, 408,
    270, 408,
    390, 425,
    600, 425,
    800, 420,
    980, 390,
    990, 425,
    950, 450,
    160, 450,
    fill="#bd5000",
    outline=""
)

# Carrosserie supérieure
c.create_polygon(
    270, 320,
    340, 250,
    410, 215,
    570, 210,
    680, 260,
    770, 320,
    fill="#222b37",
    outline="#ff9b42",
    width=3
)

# Toit noir
c.create_polygon(
    350, 250,
    420, 220,
    565, 218,
    665, 265,
    680, 310,
    300, 310,
    fill="#080d15",
    outline="#8999aa",
    width=2
)

# Vitre avant
c.create_polygon(
    580, 228,
    665, 270,
    710, 310,
    585, 310,
    fill="#071521",
    outline="#7ba4c2",
    width=2
)

# Vitre arrière
c.create_polygon(
    355, 260,
    420, 228,
    560, 225,
    560, 305,
    315, 305,
    fill="#091522",
    outline="#7ba4c2",
    width=2
)

# Montant central
c.create_line(570, 220, 570, 315,
              fill="#202c39", width=7)

# Ligne latérale orange
c.create_line(180, 370, 340, 345,
              600, 355, 850, 370,
              fill=ORANGE, width=4)

# Portières
c.create_line(560, 310, 555, 420,
              fill="#536171", width=2)

# Poignée
c.create_line(605, 340, 645, 340,
              fill="#aab5c2", width=3)

# Prise d'air latérale
c.create_polygon(
    700, 345,
    795, 340,
    830, 375,
    720, 385,
    fill="#05090e",
    outline=ORANGE,
    width=2
)

# Aération
for i in range(4):
    c.create_line(
        735 + i*18, 350,
        750 + i*18, 375,
        fill="#75879a", width=2
    )

# Avant
c.create_polygon(
    920, 345,
    985, 375,
    1000, 410,
    955, 405,
    fill="#171d27",
    outline=ORANGE,
    width=2
)

# Phares
c.create_line(
    945, 365, 975, 378,
    fill="#d9f5ff", width=5
)
c.create_line(
    950, 372, 975, 385,
    fill="#168bff", width=2
)

# Calandre
c.create_polygon(
    970, 400,
    1000, 405,
    990, 430,
    950, 425,
    fill="#020406",
    outline="#65768a", width=2
)

# Arrière
c.create_polygon(
    100, 370,
    150, 360,
    160, 395,
    115, 405,
    fill="#141b25",
    outline=ORANGE,
    width=2
)

# Feu arrière
c.create_line(
    105, 375, 145, 370,
    fill="#ff263e", width=5
)

# Diffuseur
c.create_polygon(
    130, 420,
    240, 430,
    270, 450,
    120, 445,
    fill="#030609",
    outline="#566779", width=2
)

# Roues
def wheel(x, y):
    c.create_oval(
        x-66, y-66, x+66, y+66,
        fill="#020305",
        outline="#69798b",
        width=4
    )

    c.create_oval(
        x-49, y-49, x+49, y+49,
        fill="#293443",
        outline="#b3c2d2",
        width=3
    )

    for angle in range(0, 360, 45):
        a = math.radians(angle)

        x1 = x + 12 * math.cos(a)
        y1 = y + 12 * math.sin(a)

        x2 = x + 43 * math.cos(a)
        y2 = y + 43 * math.sin(a)

        c.create_line(
            x1, y1, x2, y2,
            fill="#d9e1eb", width=5
        )

    c.create_oval(
        x-12, y-12, x+12, y+12,
        fill=ORANGE,
        outline="white",
        width=2
    )

wheel(280, 420)
wheel(820, 420)

# Logo Bugatti
c.create_oval(
    35, 25, 115, 105,
    fill="#151a23",
    outline=ORANGE,
    width=3
)

c.create_text(
    75, 58,
    text="EB",
    fill="white",
    font=("Arial", 23, "bold")
)

c.create_text(
    75, 83,
    text="BUGATTI",
    fill=ORANGE,
    font=("Arial", 9, "bold")
)

# Titres
c.create_text(
    550, 65,
    text="BUGATTI",
    fill="white",
    font=("Arial", 32, "bold")
)

c.create_text(
    550, 108,
    text="CHIRON SUPER SPORT 300+",
    fill=ORANGE,
    font=("Arial", 17, "bold")
)

c.create_text(
    550, 565,
    text="THE ART OF HYPER SPORT",
    fill="#aab6c6",
    font=("Arial", 18, "bold")
)

c.create_text(
    550, 595,
    text="300+ MPH  |  BUGATTI",
    fill=ORANGE,
    font=("Arial", 12, "bold")
)

root.mainloop()




















import tkinter as tk
import math

root = tk.Tk()
root.title("BMW M4 - Digital Design")
root.geometry("1000x600")
root.configure(bg="#080d16")

canvas = tk.Canvas(
    root,
    width=1000,
    height=600,
    bg="#080d16",
    highlightthickness=0
)
canvas.pack()

# Fond
canvas.create_oval(100, 400, 900, 570, fill="#101c2c", outline="")
canvas.create_line(50, 490, 950, 490, fill="#35465b", width=2)

# Ombre
canvas.create_oval(170, 415, 850, 510, fill="#030609", outline="")

# Carrosserie principale
canvas.create_polygon(
    130, 395,
    160, 340,
    260, 310,
    345, 235,
    570, 225,
    680, 300,
    800, 325,
    860, 375,
    870, 425,
    820, 445,
    180, 445,
    130, 425,
    fill="#0878db",
    outline="#53baff",
    width=3
)

# Toit
canvas.create_polygon(
    275, 305,
    355, 235,
    565, 225,
    665, 305,
    fill="#0756a3",
    outline="#65c6ff",
    width=3
)

# Vitres
canvas.create_polygon(
    300, 300,
    365, 250,
    455, 250,
    455, 300,
    fill="#091522",
    outline="#a4dfff",
    width=2
)

canvas.create_polygon(
    470, 250,
    555, 245,
    630, 300,
    470, 300,
    fill="#091522",
    outline="#a4dfff",
    width=2
)

# Montant central
canvas.create_line(
    462, 245, 462, 305,
    fill="#17283c", width=7
)

# Bas de caisse
canvas.create_line(
    250, 420, 740, 420,
    fill="#043c72", width=8
)

# Portières
canvas.create_line(
    460, 310, 460, 410,
    fill="#0659a3", width=2
)
canvas.create_line(
    660, 310, 660, 410,
    fill="#0659a3", width=2
)

# Poignées
canvas.create_line(490, 345, 530, 345, fill="#c6e8ff", width=3)
canvas.create_line(685, 345, 725, 345, fill="#c6e8ff", width=3)

# Calandre BMW
canvas.create_polygon(
    785, 350, 805, 345, 825, 365,
    825, 405, 805, 420, 785, 400,
    fill="#05080d", outline="#b9dfff", width=2
)
canvas.create_line(805, 350, 805, 415, fill="#4a596b", width=3)

# Phares
canvas.create_polygon(
    835, 340, 870, 355, 875, 378,
    840, 372,
    fill="#d9f5ff", outline="#ffffff", width=2
)

# Feux arrière
canvas.create_polygon(
    135, 355, 170, 350, 175, 380,
    135, 390,
    fill="#ff243f", outline="#ff8795", width=2
)

# Roues
def wheel(x, y):
    canvas.create_oval(
        x-58, y-58, x+58, y+58,
        fill="#05070b", outline="#6b788b", width=4
    )
    canvas.create_oval(
        x-43, y-43, x+43, y+43,
        fill="#263345", outline="#a5b9cf", width=3
    )

    # Rayons
    for angle in range(0, 360, 45):
        a = math.radians(angle)
        x1 = x + 12 * math.cos(a)
        y1 = y + 12 * math.sin(a)
        x2 = x + 38 * math.cos(a)
        y2 = y + 38 * math.sin(a)

        canvas.create_line(
            x1, y1, x2, y2,
            fill="#d7e5f5", width=4
        )

    canvas.create_oval(
        x-11, y-11, x+11, y+11,
        fill="#168bff", outline="white", width=2
    )

wheel(280, 420)
wheel(735, 420)

# Logo BMW stylisé
canvas.create_oval(
    35, 30, 105, 100,
    fill="#111923", outline="white", width=3
)
canvas.create_oval(
    45, 40, 95, 90,
    fill="#168bff", outline="white", width=2
)
canvas.create_rectangle(69, 40, 71, 90, fill="white", outline="")
canvas.create_rectangle(45, 64, 95, 66, fill="white", outline="")

canvas.create_text(
    70, 65,
    text="BMW",
    fill="white",
    font=("Arial", 10, "bold")
)

# Texte
canvas.create_text(
    500, 60,
    text="BMW M PERFORMANCE",
    fill="#168bff",
    font=("Arial", 25, "bold")
)

canvas.create_text(
    500, 100,
    text="ULTIMATE DRIVING MACHINE",
    fill="#a5b4c7",
    font=("Arial", 11)
)

canvas.create_text(
    500, 550,
    text="BMW M4  |  DIGITAL CONCEPT",
    fill="white",
    font=("Arial", 17, "bold")
)

root.mainloop()