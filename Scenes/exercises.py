from manim import *


class firstExercise(Scene):
	def construct(self):
		exercise_text = Tex(r'\textbf{Aufgabe 1:} \\Erkläre, warum bei mehr Spalten die Hauptmaxima höher und schmaler werden.')
		exercise_text.scale(0.8)
		exercise_text.to_edge(UP)

		solution_text = Tex(
			r'\begin{itemize}     \item \textbf{Schmaler:} Je mehr Spalten man hat, desto mehr Minima gibt es. Da ein Maximum immer von zwei Minima beschränkt ist, sind die Maxima bei mehr Minima schmaler.     \item \textbf{Höher:} Bei mehr Spalten überlagern sich an den Maxima mehr Wellen, was zu einer höheren Amplitude führt. \end{itemize}'
		)
		solution_text.scale(0.8).shift(DOWN)

		# Write exercise
		self.play(Write(exercise_text))
		self.wait(2)
		self.play(Write(solution_text))

class secondExercise(Scene):
	def construct(self):
		# Exercise text
		exercise_text = Tex(
                r'{\textbf{Aufgabe 2:} \\In einem Mehrfachspaltversuch wird Licht auf ein Spaltgitter mit einem Spaltabstand von $1,2mm$ gestrahlt. Auf einem Schirm in der Entfernung $1,8m$ vom Spaltgitter erscheint das zweite Maximum in einem abstand von $1,8cm$ von dem nullten Maximum. \\Berechne die Wellenlänge $\lambda$. Gib sie in Nanometern an und überprüfe, ob sie im sichtbaren Bereich liegt.}'
		)
		exercise_text.scale(0.8)
		exercise_text.to_edge(UP)

		# solution text
		solution_text = Tex(r'{$\lambda = \frac{g \cdot a_k}{k \cdot \sqrt{e^2 + a_k^2}}$}',
		r'{$\lambda = \frac{(1,2 \cdot 10^{-3}m) \cdot (1,8 \cdot 10^{-2}m)}{2 \cdot \sqrt{(1,8m)^2+(1.8m \cdot 10^{-2})^2}} \approx \frac{2,16 \cdot 10^{-8}m^2}{3.6m}$\\$=6 \cdot 10^{-9}m = 600nm$}'
		)
		solution_text.scale(0.8).shift(DOWN)

		# Write exercise
		self.play(Write(exercise_text))
		self.wait(2)
		self.play(Write(solution_text))
