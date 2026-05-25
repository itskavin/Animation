from manim import *

class ParametersToModel(Scene):
    def construct(self):
        # 1. Background Setup (0s-0.5s)
        # Create a subtle blue grid background
        grid = NumberPlane(
            x_range=[-8, 8, 1],
            y_range=[-4.5, 4.5, 1],
            background_line_style={
                "stroke_color": BLUE_E,
                "stroke_width": 1,
                "stroke_opacity": 0.3
            },
            axis_config={
                "stroke_opacity": 0,
            }
        )
        self.play(FadeIn(grid), run_time=0.5)
        
        # 2. Split-Text Appearance (0.5s-1.7s)
        # Create text for "1.5 Billion Parameters"
        text_1_5 = Text("1.5", font_size=48)
        text_billion = Text("Billion", font_size=48)
        text_parameters = Text("Parameters", font_size=48)
        
        # Arrange text in a line at the top center
        text_group = VGroup(text_1_5, text_billion, text_parameters).arrange(RIGHT, buff=0.3)
        text_group.to_edge(UP, buff=1.5)
        
        # Animate text appearance with stagger
        self.play(
            Write(text_1_5),
            Write(text_billion),
            Write(text_parameters),
            lag_ratio=0.4,  # Creates a flow-like reveal
            run_time=2.0    # Increased from 1.2 to 2.0 for slower text writing
        )
        
        # 3. Show DeepSeek Logo (1.7s-2.7s)
        # Import and position the DeepSeek logo
        logo = SVGMobject("deepseek.svg", height=1.5)
        logo.scale(0.8)
        logo.to_edge(DOWN, buff=1.5)
        
        # Fade in the logo
        self.play(FadeIn(logo), run_time=1.0)
        
        # 4. Words Flying In (2.7s-5.1s)
        # Move each word toward the logo with easing
        target_position = logo.get_top() + UP * 0.2  # Position just above the logo
        
        # Move "1.5" to the logo
        self.play(
            text_1_5.animate.move_to(target_position).fade(1),
            rate_func=rate_functions.ease_in_out_sine,
            run_time=0.8
        )
        
        # Move "Billion" to the logo
        self.play(
            text_billion.animate.move_to(target_position).fade(1),
            rate_func=rate_functions.ease_in_out_sine,
            run_time=0.8
        )
        
        # Move "Parameters" to the logo
        self.play(
            text_parameters.animate.move_to(target_position).fade(1),
            rate_func=rate_functions.ease_in_out_sine,
            run_time=0.8
        )
        
        # 5. Logo Center & Exit (5.1s-7.3s)
        # Move logo to center and scale up
        self.play(
            logo.animate.move_to(ORIGIN).scale(1.5),  # Scale to 1.2x original size
            run_time=1.0
        )
        
        # Hold for a moment
        self.wait(0.5)
        
        # Smoothly undraw the logo
        self.play(Uncreate(logo), run_time=1.0, rate_func=smooth)

        # Brief hold at the end
        self.wait(0.3)
    