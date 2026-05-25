from manim import *

class OllamaToOpenWebUI(Scene):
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

        # Load logos
        ollama_logo = SVGMobject("ollama.svg", fill_color=WHITE, stroke_width=0).scale(2)
        openwebui_logo = SVGMobject("openwebui.svg", fill_color=WHITE, stroke_width=0).scale(2)

        # Center both
        ollama_logo.move_to(ORIGIN)
        openwebui_logo.move_to(ORIGIN)

        # Step 1: Draw Ollama logo
        self.play(DrawBorderThenFill(ollama_logo, run_time=1.5, rate_func=smooth))

        # Step 2: Morph to OpenWebUI logo
        self.play(
            Transform(ollama_logo, openwebui_logo, path_arc=PI/2),
            run_time=2,
            rate_func=smooth,
        )
        self.wait(0.5)

        # Step 3: Un-draw the OpenWebUI logo to finish
        self.play(Uncreate(ollama_logo, run_time=1, rate_func=smooth))

        self.wait(1)
