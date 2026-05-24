"""
gravity_example.py

First deliverable for "Stick Figures IN Science" – educational science animations.

Demonstrates basic gravitational acceleration using a simple falling object.
This is a minimal test scene. Future scenes will feature proper stick figures.

Run (after activating venv):
    manim -pql gravity_example.py GravityDemo
    manim -pqh gravity_example.py GravityDemo   # high quality for YouTube
"""

from manim import *


class GravityDemo(Scene):
    """Simple scene showing an object falling under gravity with acceleration."""

    def construct(self):
        # 1. Title
        title = Text("Gravity Pulls Objects Downward", font_size=42, color=WHITE)
        title.to_edge(UP, buff=0.8)

        # 2. The "ball" (simple filled circle representing any object)
        ball = Circle(radius=0.45, color=RED, fill_opacity=1)
        ball.move_to(UP * 2.8)  # start high up

        # 3. Ground line
        ground = Line(LEFT * 4.5, RIGHT * 4.5, color=GREEN_E, stroke_width=8)
        ground.shift(DOWN * 3)
        ground_label = Text("Ground", font_size=22, color=GREEN_E)
        ground_label.next_to(ground, DOWN, buff=0.15)

        # 4. Gravity label / arrow hint (static for clarity)
        gravity_label = Text("g ≈ 9.8 m/s²", font_size=24, color=YELLOW)
        gravity_label.next_to(ball, RIGHT, buff=0.6)

        # 5. Initial play-in
        self.play(Write(title))
        self.play(Create(ground), Write(ground_label))
        self.play(FadeIn(ball), Write(gravity_label))
        self.wait(0.6)

        # 6. The fall – ease_in_quad gives the visual feel of real acceleration
        #    (speed increases as it falls, exactly what gravity does)
        self.play(
            ball.animate.shift(DOWN * 5.6),
            run_time=2.0,
            rate_func=rate_functions.ease_in_quad,
        )
        self.wait(0.8)

        # 7. Educational takeaway
        explanation = Text(
            "Gravity accelerates objects — they speed up as they fall",
            font_size=28,
            color=BLUE,
        )
        explanation.to_edge(DOWN, buff=0.6)

        self.play(Write(explanation))
        self.wait(2.5)

        # Optional: small pause before end
        self.wait(1)
