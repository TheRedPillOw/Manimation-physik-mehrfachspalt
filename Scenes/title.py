from manim import *


class TitleScene(Scene):
	def construct(self):
		# Titeltext für das "Mehrfachspaltexperiment"
		title = Text('Mehrfachspaltexperiment', font_size=72)
		title.to_edge(UP)

		# Untertitel
		subtitle = Text('Wie funktioniert es und wozu ist es gut?', font_size=36)
		subtitle.next_to(title, DOWN, buff=0.5)

		# Manim Logo in der rechten unteren Ecke
		manim_logo = ManimBanner()
		manim_logo.scale(0.3)  # Skaliere das Logo
		manim_logo.to_edge(DOWN + RIGHT, buff=0.3)

		# Namen Anzeigen
		names = Text('Anton, Elsie, Vincent', font_size=14)
		names.to_edge(DOWN + LEFT)

		# Animationen
		self.play(Write(title))  # Titeltext schreiben
		self.play(Write(subtitle))  # Untertitel schreiben
		self.play(manim_logo.create(), Write(names))  # Manim Logo einblenden

		# alles nacheinander ausblenden
		self.play(
			FadeOut(subtitle),
			Unwrite(manim_logo),
			title.animate.shift(ORIGIN - title.get_center()),
			Unwrite(names),
		)
		self.play(FadeOut(title))

		# Warte am Ende, um die Titelseite anzuzeigen
		self.wait(0.5)
