from manim import *

class DeepSeekIntro(Scene):
    def construct(self):
        # Background grid (NumberPlane)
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

        # Load DeepSeek logo
        deepseek_logo = SVGMobject("deepseek.svg", fill_color=WHITE, stroke_width=0).scale(2)
        deepseek_logo.move_to(ORIGIN)

        # Step 1: Draw DeepSeek logo
        self.play(DrawBorderThenFill(deepseek_logo, run_time=2, rate_func=smooth))
        self.wait(0.5)

        # Step 2: Un-draw the DeepSeek logo to finish
        self.play(Uncreate(deepseek_logo, run_time=1.5, rate_func=smooth))
        self.wait(1)
 