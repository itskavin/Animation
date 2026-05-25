from manim import *

class NvidiaLogoIntro(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        # Grid background
        grid = NumberPlane(
            background_line_style={"stroke_color": GREEN_C, "stroke_opacity": 0.15, "stroke_width": 1},
            axis_config={"stroke_opacity": 0},
        )
        self.add(grid)

        # NVIDIA logo
        logo = SVGMobject("nvidia.svg", stroke_width=2).set_color(GREEN).scale(1).move_to(ORIGIN)

        self.add(logo)

        # Step 1: Draw outline
        self.play(Create(logo, run_time=1.0))

        # Step 2: Fill logo
        self.play(logo.animate.set_style(fill_opacity=1), run_time=0.6)

        # Step 3: Unfill logo
        self.play(logo.animate.set_style(fill_opacity=0), run_time=0.6)

        # Step 4: Undraw outline
        self.play(Uncreate(logo, run_time=1.0))

        self.wait(0.5)
