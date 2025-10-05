from manim import *
import numpy as np


class Welle(ThreeDScene):
	def construct(self):
		self.set_camera_orientation(
			phi=60 * DEGREES, theta=5 * DEGREES, gamma=2.5 * DEGREES, frame_center=[-0, 0, 0]
		)

		time_tracker = ValueTracker(0)

		# =======first wave=======
		def straightWave(x, y, t):
			z = 0.3 * np.sin(4 * (x + t))
			return np.array([x, y, z])

		wave = always_redraw(
			lambda: Surface(
				lambda u, v: straightWave(u, v, time_tracker.get_value()),
				v_range=[-5, 5],  # y_range
				u_range=[2, 7],  # x_range
				resolution=32,
				checkerboard_colors=[BLUE_D, BLUE_E],
			)
		)

		def slits(*, number=2, dimensions=[0.2, 10, 1.2], slit_width=0.25):
			wall_length = (dimensions[1] - number * slit_width) / (number + 1)
			dim = dimensions
			dim[1] = wall_length
			walls = VGroup()
			for i in range(number + 1):
				y_pos = i * (wall_length + slit_width)
				wall = Prism(dimensions=dim, fill_color=GREY).move_to([0, y_pos, 0])
				walls.add(wall)
			return walls.move_to([0, (wall_length - dimensions[1]) / 2, 0])

		self.add(wave)
		self.add(slits(number=4).move_to([2, 0, 0]))
		# self.play(time_tracker.animate.increment_value(2/3), run_time=2, rate_func=linear)
