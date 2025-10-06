from manim import *
import numpy as np


class Welle(ThreeDScene):
	def construct(self):
		self.set_camera_orientation(
			phi=60 * DEGREES,
			theta=0 * DEGREES,
			frame_center=[-0, 0, 0],
		)

		time_tracker = ValueTracker(0)

		# =======first wave=======
		def straightWave(x, y, t):
			z = 0.3 * np.sin(4 * (x + t))
			return np.array([x, y, z])

		first_wave = always_redraw(
			lambda: Surface(
				lambda u, v: straightWave(u, v, time_tracker.get_value()),
				v_range=[-5, 5],  # y_range
				u_range=[2, 7],  # x_range
				resolution=[32, 1],
				checkerboard_colors=[BLUE_D, BLUE_E],
			)
		).set_opacity(1)

		# =====wall with slits=====
		def slits(*, number=2, dimensions=[0.2, 10, 1.5], slit_width=0.25):
			wall_length = (dimensions[1] - number * slit_width) / (number + 1)
			dim = dimensions
			dim[1] = wall_length
			walls = VGroup()
			for i in range(number + 1):
				y_pos = i * (wall_length + slit_width)
				wall = Prism(
					dimensions=dim,
					fill_color=GREY,
				).move_to([0, y_pos, 0])
				walls.add(wall)
			return walls.set_opacity(1).move_to([0, (wall_length - dimensions[1]) / 2, 0])

		# ======secondary wave======
		def roundWave(x, y, t):
			z = 0.3 * np.sin(4 * (np.sqrt(x**2 + y**2) - t))
			return z

		def interferentWaves(x, y, t, *, number=3, width=10):
			dist = width / (number + 1)
			y_offset = width / 2
			z = 0
			y_pos = 0
			for i in range(1, number + 1):
				y_pos = (i * dist) - y_offset
				z += roundWave(x - 1.7, y + y_pos, t)
			return np.array([x, y, z])

		second_wave = always_redraw(
			lambda: Surface(
				lambda u, v: interferentWaves((u), v, time_tracker.get_value()),
				v_range=[-7, 7],  # y_range
				u_range=[-7, 1.7],  # x_range
				resolution=64,
				checkerboard_colors=[BLUE_D, BLUE_E],
			).set_opacity(1)
		)

		third_wave = always_redraw(
			lambda: Surface(
				lambda u, v: interferentWaves(u, v, time_tracker.get_value()),
				v_range=[-20, 20],
				u_range=[-20, 1.7],
				resolution=128,
				fill_color=BLUE_D,
			).set_opacity(1)
		)

		self.add(first_wave)
		self.add(slits(number=3).move_to([1.8, 0, 0]))
		self.add(second_wave)
		self.play(
			time_tracker.animate.increment_value(2),
			run_time=4,
			rate_func=linear,
		)
		self.move_camera(zoom=0.5, phi=50 * DEGREES, theta=0 * DEGREES)
		self.remove(second_wave)
		self.play(Write(third_wave))
		self.play(FadeToColor(third_wave, BLUE_E), run_time=0.5)
		self.wait()
