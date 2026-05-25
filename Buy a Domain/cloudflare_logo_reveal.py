from manim import *

class CloudflareLogoReveal(Scene):
    def construct(self):
        # Set black background
        self.camera.background_color = BLACK

        # Background grid with Cloudflare orange theme
        grid = NumberPlane(
            x_range=[-8, 8, 1],
            y_range=[-4.5, 4.5, 1],
            background_line_style={
                "stroke_color": "#F38020",  # Cloudflare orange
                "stroke_opacity": 0.2,
                "stroke_width": 1,
            },
            axis_config={
                "stroke_opacity": 0,
            }
        )
        
        # Fade in the grid background (0s - 0.5s)
        self.play(FadeIn(grid), run_time=0.5)

        # Load Cloudflare logo
        logo = SVGMobject("Cloudflare_Logo.svg", stroke_width=2)
        logo.set_color("#F38020")  # Cloudflare orange color
        logo.scale(1.2)  # Adjust size as needed
        logo.move_to(ORIGIN)

        # Step 1: Draw border then fill the logo (0.5s - 2.5s)
        self.play(DrawBorderThenFill(logo, run_time=2.0, rate_func=smooth))
        
        # Hold the filled logo (2.5s - 3.5s)
        self.wait(1.0)

        # Step 2: Unfill logo (3.5s - 4.1s)
        self.play(logo.animate.set_style(fill_opacity=0), run_time=0.6)

        # Step 3: Undraw the outline (4.1s - 5.0s)
        self.play(
            Uncreate(logo, run_time=0.9, rate_func=smooth)
        )

        # Brief final pause with grid
        self.wait(0.2)
        
        # Fade out grid (optional)
        self.play(FadeOut(grid), run_time=0.3)
