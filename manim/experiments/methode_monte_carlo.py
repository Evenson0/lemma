from manim import *
import numpy as np

class MethodeMonteCarlo(Scene):
    def construct(self):
        # Titre de la scène
        titre = Text("Méthode de Monte Carlo").to_edge(UP)
        self.play(Write(titre))
        self.wait(2)

        # Initialiser la position de base pour les formules qui vont descendre
        position_y = 2.1  # Plus d'espace avec le titre
        espace = 1.1  # L'espace entre chaque ligne
        lignes_actuelles = []  # Liste pour suivre les lignes ajoutées

        # Fonction pour afficher les lignes de la démonstration
        def afficher_ligne(equation):
            nonlocal position_y
            position = MathTex(equation).scale(0.8).move_to([0, position_y, 0])
            self.play(Write(position))
            lignes_actuelles.append(position)
            position_y -= espace
            self.wait(1)

            if position_y < -2.5:
                self.play(*[FadeOut(ligne) for ligne in lignes_actuelles], run_time=2)
                lignes_actuelles.clear()
                position_y = 2.1

        # Illustration de la loi des grands nombres avec une simulation
        afficher_ligne(r"\text{Simulation de la loi des grands nombres avec une pièce équilibrée}")

        # Graphique montrant la convergence de la moyenne avec graduations
        axes = Axes(
            x_range=[0, 500, 100],
            y_range=[0, 1, 0.5],
            x_length=7,
            y_length=4,
            axis_config={"color": GREY},
            x_axis_config={
                "label_direction": DOWN,
                "include_ticks": True,
                "tick_size": 0.05,
                "include_numbers": True
            },
            y_axis_config={
                "label_direction": LEFT,
                "include_ticks": True,
                "tick_size": 0.05,
                "include_numbers": True,
                "decimal_number_config": {"num_decimal_places": 1}
            }
        )

        # Déplacer le graphique vers le bas
        axes.shift(DOWN * 1.2)  # Déplace le graphique de 2 unités vers le bas

        labels = axes.get_axis_labels(x_label="n", y_label="Moyenne")
        # Ajouter les graduations numérotées manuellement
        x_numbers = axes.get_x_axis().add_numbers(np.arange(0, 501, 100))
        y_numbers = axes.get_y_axis().add_numbers(np.arange(0, 1.1, 0.5))
        self.play(Create(axes), Write(labels))
        #self.play(Create(x_numbers), Create(y_numbers))



        self.wait(1)

        # Simulation de lancer de pièces
        n = 500
        x = np.random.binomial(1, 0.5, n)
        moyenne = np.cumsum(x) / np.arange(1, n + 1)
        graph = axes.plot_line_graph(
            x_values=np.arange(1, n + 1),
            y_values=moyenne,
            line_color=BLUE
        )

        # Ajouter le graphique de la moyenne
        self.play(Create(graph))

        # Créer manuellement des lignes horizontales
        epsilon = 0.03
        ligne_centrale = Line(
            axes.c2p(0, 0.5), axes.c2p(500, 0.5),
            color=RED, stroke_width=2, stroke_opacity=0.7
        )
        ligne_sup = DashedLine(
            axes.c2p(0, 0.5 + epsilon), axes.c2p(500, 0.5 + epsilon),
            color=ORANGE, stroke_width=2, stroke_opacity=0.7
        )
        ligne_inf = DashedLine(
            axes.c2p(0, 0.5 - epsilon), axes.c2p(500, 0.5 - epsilon),
            color=ORANGE, stroke_width=2, stroke_opacity=0.7
        )

        # Ajouter les lignes horizontales à la scène
        self.play(Create(ligne_centrale), Create(ligne_sup), Create(ligne_inf))
        self.wait(3)

        # Effacer le graphique et les lignes horizontales
        self.play(FadeOut(axes), FadeOut(graph), FadeOut(labels), FadeOut(ligne_centrale), FadeOut(ligne_sup), FadeOut(ligne_inf))
        self.wait(1)

        # Effacer le tableau après l'étape
        self.play(*[FadeOut(ligne) for ligne in lignes_actuelles], run_time=2)
        lignes_actuelles.clear()
        position_y = 1.1

        # Définition mathématique de la méthode de Monte Carlo
        afficher_ligne(r"\text{On utilise la méthode de Monte Carlo pour estimer } I(h) = \int_0^1 h(x) \, dx")

        # Transition vers l'intégration Monte Carlo
        #afficher_ligne(r"\text{Intégration Monte Carlo}")

        # Effacer le tableau après l'étape
        self.play(*[FadeOut(ligne) for ligne in lignes_actuelles], run_time=2)
        lignes_actuelles.clear()
        position_y = 1.1

        # Exemple d'intégration de Monte Carlo
        afficher_ligne(r"\text{Soit } h(x) = \frac{1}{\sqrt{2\pi}} e^{-x^2/2}, \text{ on estime } I(h) = \int_0^1 h(x) \, dx")

        # Simulation Monte Carlo pour estimer l'intégrale
        n_points = 10000
        x_values = np.random.uniform(0, 1, n_points)
        h_values = (1 / np.sqrt(2 * np.pi)) * np.exp(-x_values ** 2 / 2)
        estimation = np.mean(h_values)

        estimation_tex = rf"\text{{Estimation avec Monte Carlo : }} {round(estimation, 4)}"
        valeur_exacte_tex = r"\text{Valeur exacte : } \Phi(1) - \Phi(0) = 0.3413"

        afficher_ligne(estimation_tex)
        afficher_ligne(valeur_exacte_tex)

        # Effacer le tableau après cette étape
        self.play(*[FadeOut(ligne) for ligne in lignes_actuelles], run_time=2)
        lignes_actuelles.clear()
        position_y = 1.1

        # Comparaison des estimations pour n=100 et n=1000
        afficher_ligne(r"I = \int_0^1 \cos(2\pi x) \, dx, \text{ pour } n = 100")
        afficher_ligne(r"\text{Estimation : } 0.0032")  # Exemple de valeur, ajustez si nécessaire

        # Effacer le tableau après cette étape
        self.play(*[FadeOut(ligne) for ligne in lignes_actuelles], run_time=2)
        lignes_actuelles.clear()
        position_y = 1.1

        afficher_ligne(r"I = \int_0^1 \cos(2\pi x) \, dx, \text{ pour } n = 1000")
        afficher_ligne(r"\text{Estimation : } 0.0001")  # Exemple de valeur, ajustez si nécessaire

        self.wait(4)
