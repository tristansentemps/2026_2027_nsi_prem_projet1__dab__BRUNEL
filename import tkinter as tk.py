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