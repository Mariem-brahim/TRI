from flask import Flask, render_template, redirect, url_for, flash
import random

app = Flask(__name__)
app.secret_key = "cle_secrete_pour_flash"

# --- Logique métier ---
class Colis:
    def __init__(self, id_colis, priorite, poids, ordre, destination=None):
        self.id = id_colis
        self.priorite = priorite
        self.poids = poids
        self.ordre = ordre
        self.destination = destination

# Stockage en mémoire
file_reception = []
pile_camion = []
ids_utilises = set()

def generer_colis():
    id_c = random.randint(1000, 9999)
    while id_c in ids_utilises:
        id_c = random.randint(1000, 9999)
    priorite = random.randint(1, 5)
    poids = round(random.uniform(0.5, 30.0), 2)
    ordre = len(file_reception) + len(pile_camion) + 1
    ids_utilises.add(id_c)
    return Colis(id_c, priorite, poids, ordre)

def pile_pour_affichage():
    # ✅ مهم: نحول reversed إلى list حتى length يشتغل وحتى ما يستهلك iterator
    return list(reversed(pile_camion))

# --- Routes Flask ---

@app.route("/")
def index():
    return render_template(
        "index.html",
        file=file_reception,
        pile=pile_pour_affichage(),
        active_sort=None
    )

@app.route("/ajouter")
def ajouter():
    nouveau = generer_colis()
    file_reception.append(nouveau)
    flash(f"Colis {nouveau.id} ajouté à la file.", "success")
    return redirect(url_for("index"))

@app.route("/traiter")
def traiter():
    if file_reception:
        colis = file_reception.pop(0)
        pile_camion.append(colis)
        flash(f"Colis {colis.id} chargé dans le camion.", "info")
    else:
        flash("La file est vide !", "warning")
    return redirect(url_for("index"))

@app.route("/decharger")
def decharger():
    if pile_camion:
        colis = pile_camion.pop()
        flash(f"Colis {colis.id} déchargé du camion.", "danger")
    else:
        flash("Le camion est vide !", "warning")
    return redirect(url_for("index"))

@app.route("/trier_file")
def trier_file():
    # Tri à bulles (Priorité décroissante, puis ordre croissant)
    n = len(file_reception)
    for i in range(n):
        for j in range(0, n - i - 1):
            c1, c2 = file_reception[j], file_reception[j + 1]
            if (c1.priorite < c2.priorite) or (c1.priorite == c2.priorite and c1.ordre > c2.ordre):
                file_reception[j], file_reception[j + 1] = file_reception[j + 1], file_reception[j]

    flash("File triée par priorité (5 → 1) puis ordre d'arrivée.", "secondary")
    # ✅ نرجّع مباشرة render_template حتى يبقى زرّ tri مضغوط
    return render_template(
        "index.html",
        file=file_reception,
        pile=pile_pour_affichage(),
        active_sort="file"
    )

@app.route("/trier_pile")
def trier_pile():
    # Tri par insertion (Poids croissant)
    for i in range(1, len(pile_camion)):
        cle = pile_camion[i]
        j = i - 1
        while j >= 0 and cle.poids < pile_camion[j].poids:
            pile_camion[j + 1] = pile_camion[j]
            j -= 1
        pile_camion[j + 1] = cle

    flash("Camion trié par poids (croissant).", "secondary")
    # ✅ نرجّع مباشرة render_template حتى يبقى زرّ tri مضغوط
    return render_template(
        "index.html",
        file=file_reception,
        pile=pile_pour_affichage(),
        active_sort="pile"
    )

if __name__ == "__main__":
    # تشغيله في المتصفح: http://127.0.0.1:5000
    app.run(debug=True)
