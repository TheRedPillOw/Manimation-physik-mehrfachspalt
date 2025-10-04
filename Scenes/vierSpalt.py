from manim import *
import numpy as np

class SecondaryWavePropagation(MovingCameraScene):
    def construct(self):
        # === Parameter ===
        end_radius = 10
        duration = 30
        num_arcs = 20
        wave_spacing = 0.5
        wave_speed = 1
        clip_x = 3
        right_wall_x = 8
        shift_left = LEFT * 5
        wall_height = 16
        detector_pixel_count = 140

        time_tracker = ValueTracker(0)

        # === Spaltblock-Parameter ===
        wall_width = 0.02
        gaps = 4  # Vier Spalte
        segment_height = 1.0
        gap_height = 0.1
        total_spaltblock_height = segment_height * (gaps + 1) + gap_height * gaps
        top_y = total_spaltblock_height / 2

        gap_y_positions = []
        wall_segments = VGroup()

        # === Quelle ===
        source = Line(
            start=shift_left + np.array([0, -top_y, 0]),
            end=shift_left + np.array([0, top_y, 0]),
            color=WHITE,
            stroke_width=4
        )
        self.add(source)

        # === Primärwellen ===
        for i in range(num_arcs):
            arc_delay = i * wave_spacing / wave_speed

            def arc_func(i=i, delay=arc_delay):
                def _arc():
                    t = time_tracker.get_value()
                    radius = wave_speed * (t - delay)
                    if radius <= 0 or radius >= end_radius or radius > clip_x:
                        return VGroup()
                    line = Line(
                        start=shift_left + np.array([radius, -top_y, 0]),
                        end=shift_left + np.array([radius, top_y, 0]),
                        color=BLUE,
                        stroke_width=3
                    )
                    return line
                return always_redraw(_arc)

            self.add(arc_func())

        # === Spaltwand ===
        for i in range(gaps + 1):
            y_pos = top_y - (segment_height / 2) - i * (segment_height + gap_height)
            segment = Rectangle(width=wall_width, height=segment_height, color=WHITE, fill_opacity=1)
            segment.move_to(np.array([clip_x, y_pos, 0]) + shift_left)
            wall_segments.add(segment)

            if i < gaps:
                gap_y = y_pos - (segment_height / 2 + gap_height / 2)
                gap_y_positions.append(gap_y)

        # === Detektor-Balken ===
        detector_bars = []
        detectors = VGroup()
        bar_width = 0.08
        bar_height = 0.001
        bar_color = YELLOW
        detector_trackers = []
        intensity_bars = []
        intensity_trackers = []
        intensity_bar_color = RED

        y_range = np.linspace(-wall_height / 2, wall_height / 2, detector_pixel_count)

        for y in y_range:
            tracker = ValueTracker(bar_height)
            bar = always_redraw(lambda y=y, t=tracker: Rectangle(
                width=bar_width,
                height=t.get_value(),
                color=bar_color,
                fill_opacity=1
            ).move_to(np.array([right_wall_x + 0.2, y, 0]) + shift_left))
            detector_trackers.append(tracker)
            detector_bars.append(bar)
            detectors.add(bar)

            i_tracker = ValueTracker(0.001)
            i_bar = always_redraw(lambda y=y, t=i_tracker: Rectangle(
                width=t.get_value(),
                height=bar_width,
                color=intensity_bar_color,
                fill_opacity=1
            ).move_to(np.array([right_wall_x + 0.4 + t.get_value()/2, y, 0]) + shift_left))
            intensity_trackers.append(i_tracker)
            intensity_bars.append(i_bar)

        self.add(detectors)
        self.add(*intensity_bars)

        # === Sekundärwellen ===
        secondary_wave_delay = clip_x / wave_speed
        color_list = [RED, GREEN, YELLOW, ORANGE, PURPLE]

        for j, gap_y in enumerate(gap_y_positions):
            gap_color = color_list[j % len(color_list)]
            for i in range(num_arcs):
                arc_delay = i * wave_spacing / wave_speed + secondary_wave_delay

                def full_arc_func(i=i, delay=arc_delay, y=gap_y, color=gap_color):
                    def _arc():
                        t = time_tracker.get_value()
                        radius = wave_speed * (t - delay)
                        if radius <= 0 or radius >= end_radius:
                            return VGroup()
                        center = np.array([clip_x, y, 0]) + shift_left
                        if radius >= (right_wall_x - clip_x):
                            for idx, y_d in enumerate(y_range):
                                if abs(y_d - y) <= radius:
                                    detector_trackers[idx].set_value(
                                        min(detector_trackers[idx].get_value() + 0.01, 2)
                                    )
                                    intensity_trackers[idx].set_value(
                                        min(intensity_trackers[idx].get_value() + 0.02, 4)
                                    )
                        start = center + np.array([0, -radius, 0])
                        end = center + np.array([0, +radius, 0])
                        arc = ArcBetweenPoints(start, end, angle=PI, color=color, stroke_width=3)
                        arc.set_fill(opacity=0)
                        return arc
                    return always_redraw(_arc)

                self.add(full_arc_func())

        # === Rechte Wand (Detektor) ===
        right_wall_segments = 20
        segment_height_right = wall_height / right_wall_segments

        for i in range(right_wall_segments):
            y = wall_height / 2 - segment_height_right / 2 - i * segment_height_right
            segment = Rectangle(width=wall_width, height=segment_height_right, color=WHITE, fill_opacity=1)
            segment.move_to(np.array([right_wall_x, y, 0]) + shift_left)
            self.add(segment)

        # === Clipping hinter Detektor ===
        absorber_rect = Rectangle(width=20, height=20, fill_color=BLACK, fill_opacity=1, stroke_opacity=0)
        absorber_rect.set_x(right_wall_x + absorber_rect.width / 2)
        absorber_rect.shift(shift_left)
        self.add(absorber_rect)

        # === Spaltwand in den Vordergrund bringen ===
        self.add(wall_segments)

        # === Interferenzgraph ===
        self.show_interference_graph(
            y_max=8,
            right_wall_x=right_wall_x,
            shift_left=shift_left
        )

        # === Kamera "von rechts einfaden lassen" ===
        self.camera.frame.save_state()                # Zielposition merken (aktuelle)
        self.camera.frame.shift(LEFT * 15)           # Startposition nach rechts versetzen
        self.play(
            self.camera.frame.animate.restore(),      # Kamera zur Zielposition bewegen
            run_time=3,
            rate_func=smooth
        )

        # === Zeit-Animation ===
        self.play(
            time_tracker.animate.set_value(end_radius / wave_speed),
            run_time=duration,
            rate_func=linear
        )

        # === Kamera-Zoom-Out ===
        self.camera.frame.save_state()
        self.play(self.camera.frame.animate.scale(3.2), run_time=3)
        self.wait(1)

        # === Szene nach rechts verschieben ===
        # self.play(
        #     self.camera.frame.animate.shift(RIGHT * 35),
        #     run_time=3,
        #     rate_func=linear
        # )
        self.wait(1)

    def show_interference_graph(self, y_max, right_wall_x, shift_left):
        wavelength = 0.5
        slit_distance = 1.0  # Abstand zwischen Spalten
        screen_distance = 10

        y_vals = np.linspace(-y_max, y_max, 800)
        beta = (np.pi * slit_distance * y_vals) / (wavelength * screen_distance)

        with np.errstate(divide='ignore', invalid='ignore'):
            A = np.sin(4 * beta) / np.sin(beta)  # Vier Spalte
            intensity = (A ** 2) / 16
            intensity[~np.isfinite(intensity)] = 1

        axes = Axes(
            x_range=[0, 1.2, 0.2],
            y_range=[-y_max, y_max, 2],
            x_length=2.5,
            y_length=2 * y_max,
            axis_config={"include_numbers": False},
        )
        axes.shift(shift_left + RIGHT * (right_wall_x + 2.5))

        graph = axes.plot_line_graph(
            x_values=intensity.tolist(),
            y_values=y_vals.tolist(),
            line_color=RED,
            add_vertex_dots=False
        )

        self.add(axes, graph)
