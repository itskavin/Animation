from manim import *

class RAMCalculationAnimation(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        # Grid background
        grid = NumberPlane(
            background_line_style={"stroke_color": BLUE_E, "stroke_opacity": 0.2, "stroke_width": 1},
            axis_config={"stroke_opacity": 0},
        )
        self.add(grid)

        # Step 1: Show 5.3 GB
        text_53 = Text("5.3 GB", font="Apple Garamond", font_size=48, color=BLUE_B)
        # Step 2: Multiply by 2
        multiply_text = Text("× 2", font="Apple Garamond", font_size=48, color=BLUE_B)
        # Step 3: Show result
        result_text = Text("= 10.6 GB", font="Apple Garamond", font_size=48, color=BLUE_B)

        group = VGroup(text_53, multiply_text, result_text).arrange(RIGHT, buff=0.5).move_to(UP * 2)
        self.play(Write(text_53), Write(multiply_text), Write(result_text))

        # Step 4: Draw arrow pointing down from result to RAM (draw style)
        arrow = CurvedArrow(start_point=result_text.get_bottom() + DOWN * 0.2, end_point=DOWN * 1.5 + result_text.get_bottom(), color=BLUE_B)
        self.play(Create(arrow))

        # Step 5: Draw RAM image below the arrow
        ram = SVGMobject("ram.svg", stroke_width=2).scale(0.7)
        ram.next_to(arrow.get_end(), DOWN, buff=0.5)
        self.play(Create(ram))

        # Optional wait
        self.wait(0.5)

        # Step 6: Clean up
        self.play(
            Unwrite(text_53),
            Unwrite(multiply_text),
            Unwrite(result_text),
            Uncreate(arrow),
            Uncreate(ram),
        )
        self.wait(0.5)
