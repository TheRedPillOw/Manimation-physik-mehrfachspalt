from manim import *
import numpy as np

class Welle(ThreeDScene):
    def construct(self):

        self.set_camera_orientation(phi=75 * DEGREES, theta=30 * DEGREES)

        time_tracker = ValueTracker(0)

        def straightWave(x,y,t):
            z = np.sin(x + t)
            return np.array([x, y, z])

        wave = always_redraw(lambda: Surface(lambda u, v: straightWave(u, v, time_tracker.get_value()), v_range=[-10, 10], u_range=[-10, 10], resolution=32, checkerboard_colors=[BLUE_D, BLUE_E],))

        self.add(wave)
        self.play(time_tracker.animate.increment_value(2), run_time=6, rate_func=linear)
