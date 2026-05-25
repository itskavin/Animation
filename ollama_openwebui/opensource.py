from manim import *

class OPIntro(Scene):
    def construct(self):
        # Background grid
        grid = NumberPlane(
            background_line_style={
                "stroke_color": BLUE_E,
                "stroke_opacity": 0.2,
                "stroke_width": 1,
            },
            axis_config={
                "stroke_opacity": 0,
            }
        )
        self.add(grid)

        # Load logo
        logo = SVGMobject("op.svg", stroke_width=1).scale(2).move_to(ORIGIN)

        # Draw logo
        self.play(DrawBorderThenFill(logo, run_time=2, rate_func=smooth))
        self.wait(0.5)

        # First remove fill
        self.play(logo.animate.set_style(fill_opacity=0), run_time=0.6)

        # Then remove stroke (outline)
        self.play(Uncreate(logo, run_time=1.2, rate_func=smooth))
        self.wait(1)
