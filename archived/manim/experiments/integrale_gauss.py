from manim import *


class IntegraleDeGauss(Scene):
    def construct(self):
        # Afficher le titre
        titre = Text("Intégrale de Gauss").to_edge(UP)
        self.play(Write(titre))

        # Afficher l'expression de l'intégrale de Gauss
        integral_eq = MathTex(r"\int_{-\infty}^{+\infty} e^{-x^2} \, dx = \sqrt{\pi}")
        self.play(Write(integral_eq))
        self.wait(2)

        # Dessiner la courbe de la fonction f(x) = e^(-x^2)
        axes = Axes(
            x_range=[-3, 3],
            y_range=[0, 1],
            axis_config={"color": GREY}
        )

        labels = axes.get_axis_labels(x_label="x", y_label="f(x)")

        # Définir la fonction e^(-x^2)
        gauss_curve = axes.plot(lambda x: np.exp(-x ** 2), x_range=[-3, 3], color=BLUE)

        # Ajouter les axes et la courbe à la scène
        self.play(Create(axes), Write(labels))
        self.play(Create(gauss_curve), run_time=3)

        # Ajouter un texte expliquant que l'aire sous la courbe est égale à √π
        aire_text = MathTex(r"\text{Aire sous la courbe} = \sqrt{\pi}").next_to(integral_eq, DOWN)
        self.play(Write(aire_text))

        # Attendre quelques instants pour que tout soit visible
        self.wait(4)
