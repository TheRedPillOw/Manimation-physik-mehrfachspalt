from manim import *

class SlitsConvergingScene(MovingCameraScene):
    def construct(self):
        # Lines very far apart: 16 units total vertical distance
        top_line_y = 8
        bottom_line_y = -8

        # Top line - continuous
        top_line = Line(LEFT * 4, RIGHT * 4).shift(UP * top_line_y)
        self.add(top_line)

        # Bottom line with slits
        num_slits = 12
        slit_width = 0.05
        slit_spacing = 0.15
        y_bottom = bottom_line_y

        # Slit centers near center
        slit_centers = [
            (i - (num_slits - 1) / 2) * slit_spacing
            for i in range(num_slits)
        ]

        # Debug: print slit centers info
        print(f"num_slits = {num_slits}")
        print(f"Length of slit_centers = {len(slit_centers)}")
        print(f"Slit centers: {slit_centers}")

        # Bottom line segments with gaps for slits
        segments = []

        def add_segment(start_x, end_x):
            if end_x > start_x:
                segments.append(Line(
                    np.array([start_x, y_bottom, 0]),
                    np.array([end_x, y_bottom, 0]),
                    stroke_width=2,
                    color=WHITE
                ))

        current_x = -4
        for center in slit_centers:
            slit_start = center - slit_width / 2
            slit_end = center + slit_width / 2
            add_segment(current_x, slit_start)
            current_x = slit_end
        add_segment(current_x, 4)

        bottom_line = VGroup(*segments)
        self.add(bottom_line)

        # Target point on top line (x = -1.5)
        target_x = -1.5
        target_y = top_line.get_center()[1]
        target_point = np.array([target_x, target_y, 0])

        # Rays from slits to target point, yellow
        rays = VGroup()
        for center in slit_centers:
            start = np.array([center, y_bottom, 0])
            ray = Line(start, target_point, stroke_width=1, color=YELLOW)
            rays.add(ray)
        self.add(rays)

        # Initial camera frame to show both lines with margin
        initial_frame_width = 9
        initial_frame_height = (top_line_y - bottom_line_y) + 3  # extra margin

        self.camera.frame.set(width=initial_frame_width, height=initial_frame_height)
        self.camera.frame.move_to(np.array([0, (top_line_y + bottom_line_y) / 2, 0]))
        self.wait(2)

        # Zoom-in to bottom slits (bottom line ~3/4 down)
        slit_region_width = 2
        slit_region_height = 1.5

        frame_center_y = y_bottom + (0.25 * slit_region_height)
        frame_center = np.array([0, frame_center_y, 0])

        self.play(
            self.camera.frame.animate.move_to(frame_center).set(
                width=slit_region_width,
                height=slit_region_height
            ),
            run_time=3
        )
        self.wait(1)

        # Select middle slit pair safely
        i = (num_slits // 2) - 1
        print(f"Using slit pair indices: {i} and {i+1}")

        # Safety check (can be removed after debugging)
        if i < 0 or i >= num_slits - 1:
            raise ValueError(f"Index i={i} is out of valid range for num_slits={num_slits}")

        arrow_stroke_width = 6
        arrow_y_offset = -0.1  # shift arrow slightly below slit line

        slit_i_right_x = slit_centers[i] + slit_width / 2
        slit_ip1_left_x = slit_centers[i + 1] - slit_width / 2

        print(f"slit_i_right_x = {slit_i_right_x}, slit_ip1_left_x = {slit_ip1_left_x}")

        mid_x = (slit_i_right_x + slit_ip1_left_x) / 2
        mid_point = np.array([mid_x, y_bottom + arrow_y_offset, 0])

        # Create left half arrow starting and ending at mid_point (zero length)
        left_half = Arrow(
            start=mid_point,
            end=mid_point,
            buff=0,
            stroke_width=arrow_stroke_width,
            color=BLUE,
            tip_length=0.2
        )
        # Create right half arrow starting and ending at mid_point (zero length)
        right_half = Arrow(
            start=mid_point,
            end=mid_point,
            buff=0,
            stroke_width=arrow_stroke_width,
            color=BLUE,
            tip_length=0.2
        )

        self.add(left_half, right_half)

        # Animate left half arrow growing from mid_point to slit_i_right_x
        self.play(
            left_half.animate.put_start_and_end_on(mid_point, np.array([slit_i_right_x, y_bottom + arrow_y_offset, 0])),
            right_half.animate.put_start_and_end_on(mid_point, np.array([slit_ip1_left_x, y_bottom + arrow_y_offset, 0])),
            run_time=2
        )
        self.wait(3)
