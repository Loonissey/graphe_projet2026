import networkx as nx
import matplotlib.pyplot as plt
import random

# --- 1. PARAMÈTRES DE LA SIMULATION ---
NB_NOEUDS = 150         # Nombre de personnes
PROBA_CONNEXION = 0.025    # Chance que deux personnes se connaissent
PROBA_INFECTION = 0.5    # 50% de chance de contaminer un voisin
PROBA_GUERISON = 0.2    # 20% de chance de guérir à chaque tour
DUREE_SIMULATION = 150   # Nombre d'étapes

# --- 2. CRÉATION DU GRAPHE (Réseau Social) ---
# On utilise un modèle "Watts-Strogatz" qui imite bien les réseaux sociaux réels (petits groupes)
# k=4 signifie que chaque personne a environ 4 amis proches au départ
G = nx.watts_strogatz_graph(n=NB_NOEUDS, k=4, p=PROBA_CONNEXION)

# Initialisation des états : 'S' (Sain), 'I' (Infecté), 'R' (Rétabli/Guéri)
# Tout le monde commence Sain (S)
etats = {noeud: 'S' for noeud in G.nodes()}

# On choisit le Patient Zéro au hasard
patient_zero = random.choice(list(G.nodes()))
etats[patient_zero] = 'I'

# Position fixe des nœuds pour que le graphe ne bouge pas pendant l'animation
pos = nx.spring_layout(G) 

# --- 3. FONCTIONS DE DESSIN ---
def dessiner_graphe(step):
    plt.cla() # Nettoyer la figure précédente
    
    # On crée une liste de couleurs basée sur l'état de chaque nœud
    couleurs = []
    for noeud in G.nodes():
        if etats[noeud] == 'S':
            couleurs.append('cornflowerblue') # Sain = Bleu
        elif etats[noeud] == 'I':
            couleurs.append('firebrick')      # Infecté = Rouge
        else:
            couleurs.append('mediumseagreen') # Guéri = Vert
            
    nx.draw(G, pos, node_color=couleurs, with_labels=False, node_size=100, edge_color="gray")
    plt.title(f"Simulation Virus - Étape {step}")
    plt.pause(0.5) # Pause de 0.5s pour voir l'animation

# --- 4. BOUCLE DE SIMULATION ---
plt.ion() # Mode interactif pour l'animation
plt.figure(figsize=(10, 8))

for step in range(DUREE_SIMULATION):
    dessiner_graphe(step)
    
    # Dictionnaire pour stocker les changements du prochain tour
    nouveaux_etats = etats.copy()
    
    compteur_infectes = 0
    
    for noeud in G.nodes():
        if etats[noeud] == 'I':
            compteur_infectes += 1
            
            # A. Tenter d'infecter les voisins
            voisins = list(G.neighbors(noeud))
            for voisin in voisins:
                if etats[voisin] == 'S': # On ne contamine que les Sains
                    # La fameuse "formule" : tirage aléatoire
                    if random.random() < PROBA_INFECTION:
                        nouveaux_etats[voisin] = 'I'
            
            # B. Tenter de guérir soi-même
            if random.random() < PROBA_GUERISON:
                nouveaux_etats[noeud] = 'R'
    
    # Mise à jour officielle des états pour le tour suivant
    etats = nouveaux_etats
    
    # Si plus personne n'est infecté, on arrête
    if compteur_infectes == 0:
        print("Épidémie terminée !")
        break

plt.ioff()
plt.show()