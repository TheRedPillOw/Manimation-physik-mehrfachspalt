from manim import *
import numpy as np

class Welle(ThreeDScene):
    def construct(self):

        self.set_camera_orientation(phi=60 * DEGREES, theta=5 * DEGREES, gamma= 2.5 * DEGREES, frame_center=[-0, 0, 0])

        time_tracker = ValueTracker(0)

        def straightWave(x,y,t):
            z = 0.3 * np.sin(4 * (x + t))
            return np.array([x, y, z])

        wave = always_redraw(lambda: Surface(lambda u, v: straightWave(u, v, time_tracker.get_value()), v_range=[-5, 5], u_range=[2, 7], resolution=32, checkerboard_colors=[BLUE_D, BLUE_E],))

        self.add(wave)
        #self.play(time_tracker.animate.increment_value(2/3), run_time=2, rate_func=linear)
