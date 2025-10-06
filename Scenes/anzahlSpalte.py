from manim import *
import numpy as np

class InterferenceComparisonAnnotatedFixed(Scene):
    def construct(self):
        y_max = 10
        screen_distance = 10
        wavelength = 0.5
        slit_distance = 1.0
        slit_width = 0.5

        def compute_intensity(N):
            y_vals = np.linspace(-y_max, y_max, 1000)
            theta = np.arctan2(y_vals, screen_distance)

            beta = (np.pi * slit_distance * np.sin(theta)) / wavelength
            alpha = (np.pi * slit_width * np.sin(theta)) / wavelength

            with np.errstate(divide='ignore', invalid='ignore'):
                envelope = (np.sin(alpha) / alpha) ** 2
                interference = (np.sin(N * beta) / np.sin(beta)) ** 2
                intensity = envelope * interference
                intensity[~np.isfinite(intensity)] = 0

            intensity /= np.max(intensity)
            return intensity, y_vals

        def create_axes(shift):
            return Axes(
                x_range=[0, 1.1, 0.2],
                y_range=[-y_max, y_max, 5],
                x_length=3,
                y_length=5.5,
                axis_config={"include_numbers": False},
            ).shift(shift)

        def create_graph(axes, intensity, y_vals):
            return axes.plot_line_graph(
                x_values=intensity.tolist(),
                y_values=y_vals.tolist(),
                line_color=RED,
                add_vertex_dots=False
            )

        def create_title(text, axes):
            return Text(text, font_size=28).next_to(axes, UP, buff=0.4)

        # Positionen
        base_x = -5
        gap = 1.2
        shift_left = np.array([base_x, 0, 0])
        shift_middle = np.array([base_x + 3 + gap, 0, 0])
        shift_right = np.array([base_x + 6 + 2 * gap, 0, 0])  # NEW: third graph position

        # === N = 3 ===
        intensity_3, y_vals_3 = compute_intensity(N=3)
        axes_3 = create_axes(shift_left)
        graph_3 = create_graph(axes_3, intensity_3, y_vals_3)
        title_3 = create_title("Anzahl Spalte = 3", axes_3)

        self.wait(1)
        self.play(Write(title_3))
        self.play(Create(axes_3))
        self.play(Create(graph_3))

        # Klammer für N = 3
        y_top_3 = 3.2
        y_bottom_3 = 1.8
        x_pos_3 = 0.01
        brace_3 = BraceBetweenPoints(
            axes_3.c2p(x_pos_3, y_bottom_3),
            axes_3.c2p(x_pos_3, y_top_3),
            direction=RIGHT
        )
        label_3 = Text("1 Nebenmaximum", font_size=24).next_to(brace_3, RIGHT, buff=0.15)
        self.play(GrowFromCenter(brace_3), Write(label_3))
        self.wait(1)

        # === N = 4 ===
        intensity_4, y_vals_4 = compute_intensity(N=4)
        axes_4 = create_axes(shift_middle)
        graph_4 = create_graph(axes_4, intensity_4, y_vals_4)
        title_4 = create_title("Anzahl Spalte = 4", axes_4)

        self.play(Write(title_4))
        self.play(Create(axes_4))
        self.play(Create(graph_4))

        # Klammer für N = 4
        y_top_4 = 4
        y_bottom_4 = 1.2
        x_pos_4 = 0.01
        brace_4 = BraceBetweenPoints(
            axes_4.c2p(x_pos_4, y_bottom_4),
            axes_4.c2p(x_pos_4, y_top_4),
            direction=RIGHT
        )
        label_4 = Text("2 Nebenmaxima", font_size=24).next_to(brace_4, RIGHT, buff=0.15)
        self.play(GrowFromCenter(brace_4), Write(label_4))
        self.wait(1)

        # === N = 7 ===
        intensity_7, y_vals_7 = compute_intensity(N=7)
        axes_7 = create_axes(shift_right)
        graph_7 = create_graph(axes_7, intensity_7, y_vals_7)
        title_7 = create_title("Anzahl Spalte = n", axes_7)

        self.play(Write(title_7))
        self.play(Create(axes_7))
        self.play(Create(graph_7))

        # Klammer für N = 7
        y_top_7 = 4.4
        y_bottom_7 = 1
        x_pos_7 = 0.01
        brace_7 = BraceBetweenPoints(
            axes_7.c2p(x_pos_7, y_bottom_7),
            axes_7.c2p(x_pos_7, y_top_7),
            direction=RIGHT
        )
        label_7 = Text("(n-2) Nebenmaxima", font_size=24).next_to(brace_7, RIGHT, buff=0.15)
        self.play(GrowFromCenter(brace_7), Write(label_7))
        self.wait(2)
