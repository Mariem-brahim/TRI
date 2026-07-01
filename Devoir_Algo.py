import random

class Colis:
    def __init__(self, id_colis, priorite, poids, ordre_arrivee, destination=None):
        self.id = id_colis
        self.priorite = priorite  # 1 à 5
        self.poids = poids
        self.ordre_arrivee = ordre_arrivee
        self.destination = destination

    def __str__(self):
        dest = self.destination if self.destination else "N/A"
        return f"[ID:{self.id} | Prio:{self.priorite} | {self.poids}kg | Arrivée n°{self.ordre_arrivee} | Dest:{dest}]"

class CentreDeTri:
    def __init__(self):
        self.file_reception = []  # FIFO
        self.pile_camion = []     # LIFO
        self.ids_utilises = set()

    # --- Gestion de la File ---
    def ajouter_colis(self):
        id_c = random.randint(1000, 9999)
        while id_c in self.ids_utilises:
            id_c = random.randint(1000, 9999)
        
        priorite = random.randint(1, 5)
        poids = round(random.uniform(0.5, 30.0), 2)
        ordre = len(self.file_reception) + len(self.pile_camion) + 1
        
        nouveau_colis = Colis(id_c, priorite, poids, ordre)
        self.file_reception.append(nouveau_colis)
        self.ids_utilises.add(id_c)
        print(f"Colis ajouté : {nouveau_colis}")

    def traiter_colis(self):
        if not self.file_reception:
            print("Erreur : La file est vide !")
            return
        colis = self.file_reception.pop(0) # FIFO: premier arrivé, premier sorti
        self.pile_camion.append(colis)
        print(f"Colis {colis.id} déplacé de la file vers le camion.")

    def decharger_camion(self):
        if not self.pile_camion:
            print("Erreur : Le camion est vide !")
            return
        colis = self.pile_camion.pop() # LIFO: dernier arrivé, premier sorti
        print(f"Colis {colis.id} déchargé du camion.")

    # --- Algorithmes de Tri ---
    
    # 1. Tri à bulles (Bubble Sort) pour la File (Priorité décroissante, puis Ordre d'arrivée)
    def trier_file(self):
        n = len(self.file_reception)
        for i in range(n):
            for j in range(0, n - i - 1):
                c1 = self.file_reception[j]
                c2 = self.file_reception[j+1]
                # Condition : Priorité plus petite OU (Priorité égale et Ordre plus grand)
                if (c1.priorite < c2.priorite) or (c1.priorite == c2.priorite and c1.ordre_arrivee > c2.ordre_arrivee):
                    self.file_reception[j], self.file_reception[j+1] = self.file_reception[j+1], self.file_reception[j]
        print("File triée par priorité (5 -> 1) et ordre d'arrivée.")

    # 2. Tri par insertion (Insertion Sort) pour la Pile (par Poids)
    def trier_pile(self):
        for i in range(1, len(self.pile_camion)):
            cle = self.pile_camion[i]
            j = i - 1
            while j >= 0 and cle.poids < self.pile_camion[j].poids:
                self.pile_camion[j + 1] = self.pile_camion[j]
                j -= 1
            self.pile_camion[j + 1] = cle
        print("Pile triée par poids croissant.")

    # --- Affichage ---
    def afficher_file(self):
        print("\n--- État de la FILE (Entrée) ---")
        for c in self.file_reception: print(c)
        if not self.file_reception: print("Vide")

    def afficher_pile(self):
        print("\n--- État de la PILE (Camion) ---")
        for c in reversed(self.pile_camion): print(c) # On affiche du haut vers le bas
        if not self.pile_camion: print("Vide")

# --- Interface Utilisateur ---
def menu():
    centre = CentreDeTri()
    while True:
        print("\n=== MENU CENTRE DE TRI ===")
        print("1. Ajouter colis (aléatoire)")
        print("2. Traiter colis (File -> Pile)")
        print("3. Décharger camion (Retirer de la Pile)")
        print("4. Afficher file")
        print("5. Afficher pile")
        print("6. Trier file (Priorité)")
        print("7. Trier pile (Poids)")
        print("8. Quitter")
        
        choix = input("Votre choix : ")
        
        if choix == '1': centre.ajouter_colis()
        elif choix == '2': centre.traiter_colis()
        elif choix == '3': centre.decharger_camion()
        elif choix == '4': centre.afficher_file()
        elif choix == '5': centre.afficher_pile()
        elif choix == '6': centre.trier_file()
        elif choix == '7': centre.trier_pile()
        elif choix == '8': break
        else: print("Choix invalide.")

if __name__ == "__main__":
    menu()