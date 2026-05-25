from manim import *

class TamilChannelsMorph(Scene):
    def construct(self):
        # Set black background
        self.camera.background_color = BLACK

        # Background grid with subtle theme
        grid = NumberPlane(
            x_range=[-8, 8, 1],
            y_range=[-4.5, 4.5, 1],
            background_line_style={
                "stroke_color": BLUE_E,
                "stroke_opacity": 0.15,
                "stroke_width": 1,
            },
            axis_config={
                "stroke_opacity": 0,
            }
        )
        self.add(grid)

        # Load all logos (make sure these files exist in the same folder)
        # Load with original colors preserved
        zee_tamil = SVGMobject("zee_tamil.svg")
        sun_tv = SVGMobject("sun_tv.svg") 
        ktv = ImageMobject("ktv.png")
        star_vijay = ImageMobject("star_vijay.png")
        news_channel = SVGMobject("zee_tamil_news.svg")

        # Set proper colors for SVG logos that appear black
        zee_tamil.set_color("#FF6B00")  # Zee Tamil orange
        news_channel.set_color("#FF6B00")  # Zee Tamil News orange
        # sun_tv keeps its original colors from SVG

        # Scale and position all logos
        logos = [zee_tamil, sun_tv, ktv, star_vijay, news_channel]
        for logo in logos:
            logo.scale(1.2)
            logo.move_to(ORIGIN)

        # Step 1: Draw Zee Tamil logo
        current_logo = zee_tamil
        self.play(DrawBorderThenFill(current_logo, run_time=1.5, rate_func=smooth))
        self.wait(0.5)

        # Step 2: Morph Zee Tamil to Sun TV
        self.play(
            Transform(current_logo, sun_tv, path_arc=PI/3),
            run_time=2,
            rate_func=smooth,
        )
        self.wait(0.5)

        # Step 3: Transition to KTV (use fade since it's now an image)
        self.play(
            FadeOut(current_logo, run_time=1),
            FadeIn(ktv, run_time=1),
        )
        current_logo = ktv
        self.wait(0.5)

        # Step 4: Transition to Star Vijay (use fade since it's an image)
        self.play(
            FadeOut(current_logo, run_time=1),
            FadeIn(star_vijay, run_time=1),
        )
        current_logo = star_vijay
        self.wait(0.5)

        # Step 5: Transition from Star Vijay to News Channel
        self.play(
            FadeOut(current_logo, run_time=1),
            FadeIn(news_channel, run_time=1),
        )
        current_logo = news_channel
        self.wait(0.5)

        # Step 6: Final undraw
        self.play(Uncreate(current_logo, run_time=1.5, rate_func=smooth))
        self.wait(1)
