from manim import *

class AirtelWifiLogoReveal(Scene):
    def construct(self):
        # Set black background
        self.camera.background_color = BLACK

        # Background grid with Airtel red theme
        grid = NumberPlane(
            x_range=[-8, 8, 1],
            y_range=[-4.5, 4.5, 1],
            background_line_style={
                "stroke_color": "#E71C23",  # Airtel red
                "stroke_opacity": 0.2,
                "stroke_width": 1,
            },
            axis_config={
                "stroke_opacity": 0,
            }
        )
        self.play(FadeIn(grid), run_time=0.5)

        # Load WiFi logo SVG (place 'wifi.svg' in the same folder)
        logo = SVGMobject("wifi.svg", stroke_width=2)
        logo.set_color("#E71C23")  # Airtel red
        logo.scale(1.2)
        logo.move_to(ORIGIN)

        # Step 1: Draw border then fill the logo
        self.play(DrawBorderThenFill(logo, run_time=2.0, rate_func=smooth))
        self.wait(1.0)

        # Step 2: Unfill logo
        self.play(logo.animate.set_style(fill_opacity=0), run_time=0.6)

        # Step 3: Undraw the outline
        self.play(Uncreate(logo, run_time=1.0))
        self.wait(0.5)
