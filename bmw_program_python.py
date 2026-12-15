pip install customtkinter pillow
python BMW.py
import customtkinter as ctk
import json
import os

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

BLUE = "#168BFF"
BG = "#080C13"
PANEL = "#111923"

MODELS = {
    "Série 1": ["Essence", "Diesel"],
    "Série 2 Active Tourer": ["Essence", "Diesel", "Hybride rechargeable"],
    "Série 2 Gran Coupé": ["Essence", "Diesel"],
    "Série 2 Coupé": ["Essence"],
    "Série 3 Berline": ["Essence", "Diesel", "Hybride rechargeable"],
    "Série 3 Touring": ["Essence", "Diesel", "Hybride rechargeable"],
    "Série 4 Coupé": ["Essence", "Diesel"],
    "Série 4 Cabriolet": ["Essence"],
    "Série 4 Gran Coupé": ["Essence", "Diesel", "Électrique"],
    "Série 5 Berline": ["Essence", "Diesel", "Hybride rechargeable", "Électrique"],
    "Série 5 Touring": ["Essence", "Diesel", "Hybride rechargeable"],
    "Série 7": ["Essence", "Diesel", "Hybride rechargeable", "Électrique"],
    "Z4": ["Essence"],
    "X1": ["Essence", "Diesel", "Hybride rechargeable", "Électrique"],
    "X2": ["Essence", "Diesel", "Électrique"],
    "X3": ["Essence", "Diesel", "Hybride rechargeable"],
    "X4": ["Essence", "Diesel"],
    "X5": ["Essence", "Diesel", "Hybride rechargeable"],
    "X6": ["Essence", "Diesel"],
    "X7": ["Essence", "Diesel"],
    "XM": ["Hybride rechargeable"],
    "iX": ["Électrique"],
    "iX1": ["Électrique"],
    "iX2": ["Électrique"],
    "iX3": ["Électrique"],
    "i4": ["Électrique"],
    "i5": ["Électrique"],
    "i7": ["Électrique"],
    "M2": ["Essence"],
    "M3 Berline": ["Essence"],
    "M3 Touring": ["Essence"],
    "M4 Coupé": ["Essence"],
    "M4 Cabriolet": ["Essence"],
    "M5 Berline": ["Hybride rechargeable"],
    "M5 Touring": ["Hybride rechargeable"],
    "M8 Coupé": ["Essence"],
    "M8 Cabriolet": ["Essence"],
    "X5 M": ["Essence"],
    "X6 M": ["Essence"],
    "i4 M60": ["Électrique"],
}

COLORS = {
    "Noir métallisé": "#101318",
    "Blanc": "#F0F0F0",
    "Gris Brooklyn": "#737B86",
    "Bleu Portimao": "#0755A8",
    "Bleu Tanzanite": "#10274D",
    "Rouge Toronto": "#A21D27",
    "Vert Isle of Man": "#28664E",
    "Orange": "#ED762B",
}

class BMWConfigurator(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("BMW | Ultimate Configurator")
        self.geometry("1250x850")
        self.minsize(900, 650)
        self.configure(fg_color=BG)

        self.garage = []
        self.color = "Noir métallisé"

        self.create_interface()
        self.update_preview()

    def create_interface(self):

        # HEADER
        header = ctk.CTkFrame(self, fg_color=PANEL, height=75)
        header.pack(fill="x")

        ctk.CTkLabel(
            header,
            text="BMW.",
            font=("Arial", 30, "bold"),
            text_color=BLUE
        ).pack(side="left", padx=35, pady=15)

        ctk.CTkLabel(
            header,
            text="ULTIMATE CONFIGURATOR",
            font=("Arial", 13, "bold")
        ).pack(side="right", padx=35)

        # TITRE
        ctk.CTkLabel(
            self,
            text="BUILD YOUR BMW.",
            font=("Arial", 36, "bold"),
            text_color="white"
        ).pack(anchor="w", padx=35, pady=(30, 5))

        ctk.CTkLabel(
            self,
            text="Configure ta BMW idéale.",
            text_color="gray",
            font=("Arial", 14)
        ).pack(anchor="w", padx=35)

        # CONTENU
        content = ctk.CTkFrame(self, fg_color=BG)
        content.pack(fill="both", expand=True, padx=25, pady=25)

        content.grid_columnconfigure(0, weight=3)
        content.grid_columnconfigure(1, weight=2)
        content.grid_rowconfigure(0, weight=1)

        # CONFIGURATION
        left = ctk.CTkScrollableFrame(
            content,
            fg_color=PANEL,
            corner_radius=15
        )
        left.grid(row=0, column=0, sticky="nsew", padx=10)

        # RECHERCHE
        self.section(left, "01 / MODÈLE")

        self.search = ctk.CTkEntry(
            left,
            placeholder_text="Rechercher une BMW..."
        )
        self.search.pack(fill="x", padx=20, pady=8)
        self.search.bind("<KeyRelease>", self.filter_models)

        self.model = ctk.CTkComboBox(
            left,
            values=list(MODELS.keys()),
            command=self.change_model
        )
        self.model.pack(fill="x", padx=20, pady=8)
        self.model.set("M4 Coupé")

        self.engine = ctk.CTkComboBox(
            left,
            values=["Essence"]
        )
        self.engine.pack(fill="x", padx=20, pady=8)

        self.section(left, "02 / FINITION")

        self.trim = ctk.CTkComboBox(
            left,
            values=["Sport", "M Sport", "M Performance", "Competition"]
        )
        self.trim.pack(fill="x", padx=20, pady=8)
        self.trim.set("M Sport")

        self.section(left, "03 / COULEUR")

        self.color_menu = ctk.CTkComboBox(
            left,
            values=list(COLORS.keys()),
            command=self.change_color
        )
        self.color_menu.pack(fill="x", padx=20, pady=8)
        self.color_menu.set(self.color)

        self.section(left, "04 / JANTES")

        self.wheels = ctk.CTkComboBox(
            left,
            values=[
                "18 pouces",
                "19 pouces",
                "20 pouces",
                "21 pouces",
                "M Sport",
                "Forgées"
            ]
        )
        self.wheels.pack(fill="x", padx=20, pady=8)
        self.wheels.set("19 pouces")

        self.section(left, "05 / INTÉRIEUR")

        self.interior = ctk.CTkComboBox(
            left,
            values=[
                "Cuir noir",
                "Cuir rouge",
                "Cuir beige",
                "Alcantara",
                "Merino",
                "Sensatec"
            ]
        )
        self.interior.pack(fill="x", padx=20, pady=8)
        self.interior.set("Cuir noir")

        self.section(left, "06 / OPTIONS")

        self.options = {}

        option_names = [
            "Pack carbone",
            "Freins M",
            "Toit panoramique",
            "Shadow Line",
            "Harman Kardon",
            "Affichage tête haute",
            "Driving Assistant",
            "Sièges chauffants"
        ]

        for option in option_names:
            variable = ctk.BooleanVar(value=False)

            checkbox = ctk.CTkCheckBox(
                left,
                text=option,
                variable=variable,
                command=self.update_preview,
                checkbox_checked_color=BLUE
            )
            checkbox.pack(anchor="w", padx=25, pady=8)
            self.options[option] = variable

        # APERCU
        right = ctk.CTkFrame(
            content,
            fg_color=PANEL,
            corner_radius=15
        )
        right.grid(row=0, column=1, sticky="nsew", padx=10)

        ctk.CTkLabel(
            right,
            text="YOUR BMW",
            font=("Arial", 13, "bold"),
            text_color=BLUE
        ).pack(pady=(25, 10))

        self.preview = ctk.CTkLabel(
            right,
            text="BMW",
            font=("Arial", 45, "bold"),
            text_color=BLUE
        )
        self.preview.pack(pady=25)

        self.preview_model = ctk.CTkLabel(
            right,
            text="BMW M4 Coupé",
            font=("Arial", 23, "bold")
        )
        self.preview_model.pack(pady=10)

        self.details = ctk.CTkLabel(
            right,
            text="",
            justify="left",
            font=("Arial", 13),
            text_color="#C3CEDB"
        )
        self.details.pack(padx=20, pady=20, anchor="w")

        ctk.CTkButton(
            right,
            text="ACTUALISER",
            fg_color=BLUE,
            command=self.update_preview
        ).pack(fill="x", padx=20, pady=8)

        ctk.CTkButton(
            right,
            text="♥ ENREGISTRER DANS MON GARAGE",
            fg_color="#174C7D",
            command=self.save_car
        ).pack(fill="x", padx=20, pady=8)

        ctk.CTkButton(
            right,
            text="MON GARAGE",
            fg_color="#293443",
            command=self.show_garage
        ).pack(fill="x", padx=20, pady=8)

        ctk.CTkButton(
            right,
            text="EXPORTER JSON",
            fg_color="#293443",
            command=self.export
        ).pack(fill="x", padx=20, pady=8)

        ctk.CTkLabel(
            right,
            text="BMW FAN CONFIGURATOR",
            text_color="gray",
            font=("Arial", 10)
        ).pack(side="bottom", pady=20)

        self.change_model("M4 Coupé")

    def section(self, parent, title):
        ctk.CTkLabel(
            parent,
            text=title,
            font=("Arial", 16, "bold"),
            text_color=BLUE
        ).pack(anchor="w", padx=20, pady=(20, 8))

    def filter_models(self, event=None):
        query = self.search.get().lower()

        results = [
            model for model in MODELS
            if query in model.lower()
        ]

        if results:
            self.model.configure(values=results)
        else:
            self.model.configure(values=list(MODELS.keys()))

    def change_model(self, choice):
        if choice not in MODELS:
            return

        self.engine.configure(values=MODELS[choice])
        self.engine.set(MODELS[choice][0])
        self.update_preview()

    def change_color(self, choice):
        self.color = choice
        self.update_preview()

    def get_configuration(self):

        return {
            "modele": self.model.get(),
            "motorisation": self.engine.get(),
            "finition": self.trim.get(),
            "couleur": self.color_menu.get(),
            "jantes": self.wheels.get(),
            "interieur": self.interior.get(),
            "options": [
                name for name, value in self.options.items()
                if value.get()
            ]
        }

    def update_preview(self):

        config = self.get_configuration()

        self.preview.configure(
            text="BMW",
            text_color=COLORS.get(config["couleur"], BLUE)
        )

        self.preview_model.configure(
            text="BMW " + config["modele"]
        )

        details = f"""
MOTORISATION
{config['motorisation']}

FINITION
{config['finition']}

COULEUR
{config['couleur']}

JANTES
{config['jantes']}

INTÉRIEUR
{config['interieur']}

OPTIONS
{', '.join(config['options']) or 'Aucune'}
"""
        self.details.configure(text=details)

    def save_car(self):

        self.garage.append(self.get_configuration())

        with open("bmw_garage.json", "w", encoding="utf-8") as file:
            json.dump(self.garage, file, indent=4, ensure_ascii=False)

        self.popup("BMW enregistrée dans ton garage !")

    def show_garage(self):

        if os.path.exists("bmw_garage.json"):
            with open("bmw_garage.json", encoding="utf-8") as file:
                garage = json.load(file)
        else:
            garage = self.garage

        window = ctk.CTkToplevel(self)
        window.title("BMW Garage")
        window.geometry("500x500")

        ctk.CTkLabel(
            window,
            text="MON GARAGE BMW",
            font=("Arial", 25, "bold"),
            text_color=BLUE
        ).pack(pady=20)

        for index, car in enumerate(garage):
            ctk.CTkLabel(
                window,
                text=f"{index + 1}. BMW {car['modele']} - {car['couleur']}",
                font=("Arial", 14)
            ).pack(pady=8)

    def export(self):

        config = self.get_configuration()

        with open("ma_bmw.json", "w", encoding="utf-8") as file:
            json.dump(config, file, indent=4, ensure_ascii=False)

        self.popup("Configuration exportée !")

    def popup(self, message):

        window = ctk.CTkToplevel(self)
        window.geometry("350x150")
        window.title("BMW")

        ctk.CTkLabel(
            window,
            text=message,
            font=("Arial", 15, "bold")
        ).pack(expand=True)

if __name__ == "__main__":
    app = BMWConfigurator()
    app.mainloop()










