from manim import *
from pathlib import Path

from output_scene import OutputScene


class AirdropLogoReveal(OutputScene):
    def construct(self):
        asset_dir = Path(__file__).parent
        self.camera.background_color = BLACK

        grid = NumberPlane(
            x_range=[-8, 8, 1],
            y_range=[-4.5, 4.5, 1],
            background_line_style={
                "stroke_color": "#2D8CFF",
                "stroke_opacity": 0.18,
                "stroke_width": 1,
            },
            axis_config={"stroke_opacity": 0},
        )
        self.play(FadeIn(grid), run_time=0.4)

        logo = SVGMobject(str(asset_dir / "airdrop-svgrepo-com.svg"), stroke_width=2)
        logo.set_color("#2D8CFF")
        logo.scale(1.35)
        logo.move_to(ORIGIN)

        self.play(DrawBorderThenFill(logo), run_time=1.8)
        self.wait(0.5)
        self.play(logo.animate.set_style(fill_opacity=0), run_time=0.5)
        self.play(Uncreate(logo), run_time=0.9)
        self.play(FadeOut(grid), run_time=0.25)
