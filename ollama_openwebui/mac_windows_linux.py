from manim import *

class MWL(Scene):
    def construct(self):
        # Background grid
        grid = NumberPlane(
            background_line_style={
                "stroke_color": BLUE_E,
                "stroke_opacity": 0.3,
                "stroke_width": 1,
            },
            axis_config={
                "stroke_opacity": 0,
            }
        ) 
        self.add(grid) 

        # Load all logos
        apple = SVGMobject("mac.svg", stroke_width=1).set_color(WHITE).scale(1).move_to(ORIGIN)
        windows = SVGMobject("windows.svg", stroke_width=1).set_color(BLUE).scale(0.7).move_to(ORIGIN)
        linux = SVGMobject("linux.svg", stroke_width=1).scale(1.5).move_to(ORIGIN)

        # Apple: draw outline and fill
        self.play(DrawBorderThenFill(apple, run_time=1.2, rate_func=smooth))
        self.wait(0.2)

        # Morph Apple → Windows
        self.play(Transform(apple, windows, run_time=0.9, path_arc=PI / 2))
        self.wait(0.1)

        # Morph Windows → Linux
        self.play(Transform(apple, linux, run_time=0.9, path_arc=PI / 2))
        self.wait(0.2)

        # Fade out fill
        self.play(apple.animate.set_style(fill_opacity=0), run_time=0.5)

        # Undraw stroke
        self.play(Uncreate(apple, run_time=1.2, rate_func=smooth))
        self.wait(0.2)
