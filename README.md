# Graphe Projet 2026 : Simulation de Propagation Virale 🦠

## 📖 Description du Projet
À travers ce projet, j'ai choisi d'explorer l'application des **théories des graphes** à la modélisation de phénomènes biologiques et sociaux. Plutôt que de créer un labyrinthe statique, j'ai voulu visualiser une dynamique évolutive : **la propagation d'une épidémie au sein d'une population**.

L'objectif est de simuler comment un agent pathogène se transmet de "nœud en nœud" (d'individu à individu) en fonction de règles probabilistes simples, illustrant ainsi le passage de l'ordre au chaos (pandémie), puis au retour à l'équilibre (immunité collective).

## ⚙️ Fonctionnement Technique

Le projet repose sur le modèle épidémiologique **S.I.R** :
* 🟦 **Sain (S) :** Susceptible d'être infecté.
* 🟥 **Infecté (I) :** Porteur du virus et contagieux.
* 🟩 **Rétabli (R) :** Guéri et immunisé (ne peut plus être infecté).

### 1. La Structure du Graphe (L'Algorithme)
Pour générer la structure du réseau social, je n'ai pas utilisé un graphe totalement aléatoire. J'ai choisi l'algorithme de **Watts-Strogatz** (modèle *Small-World*).

* **Pourquoi ce choix ?** Contrairement à une grille parfaite ou un hasard total, ce modèle imite la réalité des réseaux sociaux humains : nous avons des groupes d'amis proches (forte connexité locale), mais aussi quelques connaissances éloignées qui permettent au virus de voyager rapidement d'un groupe à l'autre.

### 2. La "Formule" de Propagation
À chaque itération de la boucle de simulation, l'état du graphe est recalculé selon des probabilités définies :
* **Contagion :** Si un nœud est connectée à un voisin infecté, il a `x%` de chance de devenir infecté à son tour (Loi de Bernoulli).
* **Guérison :** Chaque nœud infecté a `y%` de chance de guérir naturellement à chaque tour.

## 💻 Prérequis et Installation

Le projet est codé en **Python**. Il nécessite les bibliothèques suivantes pour la gestion des graphes et l'affichage graphique.

### Bibliothèques nécessaires
* `networkx` : Pour la création et la manipulation de la structure du graphe.
* `matplotlib` : Pour le rendu visuel et l'animation en temps réel.

### Installation
Ouvrez votre terminal et exécutez la commande suivante :

```bash
pip install networkx matplotlib