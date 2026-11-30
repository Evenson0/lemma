from manim import *

# manim -pql racine2_irrationnel.py RacineDe2Irrationnel

class RacineDe2Irrationnel(Scene):
    def construct(self):
        # Afficher le titre avec plus d'espacement
        titre = Text("Preuve que √2 est irrationnel").to_edge(UP)
        self.play(Write(titre))

        # Initialiser la position de base pour les formules qui vont descendre, plus bas que précédemment
        position_y = 1.1  # Plus d'espace avec le titre
        espace = 1.1  # L'espace entre chaque ligne
        lignes_actuelles = []  # Liste pour suivre les lignes ajoutées

        # Fonction pour afficher les lignes de la preuve
        def afficher_ligne(equation):
            nonlocal position_y
            position = MathTex(equation).move_to([0, position_y, 0])
            self.play(Write(position))
            lignes_actuelles.append(position)  # Ajouter la ligne à la liste des lignes affichées
            position_y -= espace  # Déplacer la prochaine ligne plus bas
            self.wait(1)

            # Effacer le contenu si le tableau est rempli
            if position_y < -2.5:
                self.play(*[FadeOut(ligne) for ligne in lignes_actuelles], run_time=2)
                lignes_actuelles.clear()  # Vider la liste des lignes affichées
                position_y = 1.5  # Réinitialiser la position y pour continuer

        # La démonstration
        afficher_ligne(r"\text{Supposons que } \sqrt{2} = \frac{p}{q} \text{ avec } p \text{ et } q \text{ entiers}")
        afficher_ligne(r"\text{et que la fraction est irréductible (pas de facteurs communs)}")
        afficher_ligne(r"\left(\sqrt{2}\right)^2 = \left(\frac{p}{q}\right)^2 \Rightarrow 2 = \frac{p^2}{q^2}")
        afficher_ligne(r"2q^2 = p^2")
        afficher_ligne(r"\Rightarrow p^2 \text{ est pair } \Rightarrow p \text{ est pair}")
        afficher_ligne(r"\text{Soit } p = 2k \text{, avec } k \text{ un entier}")
        afficher_ligne(r"2q^2 = (2k)^2 \Rightarrow 2q^2 = 4k^2 \Rightarrow q^2 = 2k^2")
        afficher_ligne(r"\Rightarrow q^2 \text{ est pair } \Rightarrow q \text{ est pair}")
        afficher_ligne(r"\text{p et q sont tous les deux pairs, contradiction !}")
        afficher_ligne(r"\therefore \sqrt{2} \text{ est irrationnel}")

        # Attendre quelques instants à la fin pour bien montrer la conclusion
        self.wait(3)
