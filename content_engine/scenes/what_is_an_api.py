"""Built-in Tech & AI explainer scene: "What Is an API?"."""

from manim import *


def make_box(label, color):
    box = RoundedRectangle(width=3, height=1.2, corner_radius=0.15, color=color)
    box.set_fill(color, opacity=0.15)
    text = Text(label, font_size=32).move_to(box)
    return VGroup(box, text)


class WhatIsAnAPI(Scene):
    def construct(self):
        title = Text("What Is an API?", font_size=54)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        app_box = make_box("Your App", BLUE)
        api_box = make_box("API", YELLOW)
        server_box = make_box("Server", GREEN)
        boxes = VGroup(app_box, api_box, server_box).arrange(RIGHT, buff=1.5)
        self.play(LaggedStart(*[FadeIn(box, shift=UP) for box in boxes], lag_ratio=0.3))
        self.wait(0.5)

        app_c = app_box.get_center()
        api_c = api_box.get_center()
        server_c = server_box.get_center()
        edge = 1.5
        up = UP * 0.35
        down = DOWN * 0.35

        request_arrows = VGroup(
            Arrow(
                app_c + RIGHT * edge + up,
                api_c + LEFT * edge + up,
                buff=0,
                color=BLUE,
            ),
            Arrow(
                api_c + RIGHT * edge + up,
                server_c + LEFT * edge + up,
                buff=0,
                color=BLUE,
            ),
        )
        response_arrows = VGroup(
            Arrow(
                server_c + LEFT * edge + down,
                api_c + RIGHT * edge + down,
                buff=0,
                color=GREEN,
            ),
            Arrow(
                api_c + LEFT * edge + down,
                app_c + RIGHT * edge + down,
                buff=0,
                color=GREEN,
            ),
        )
        request_labels = VGroup(
            *[
                Text("request", font_size=24, color=BLUE).next_to(arrow, UP, buff=0.1)
                for arrow in request_arrows
            ]
        )
        response_labels = VGroup(
            *[
                Text("response", font_size=24, color=GREEN).next_to(
                    arrow, DOWN, buff=0.1
                )
                for arrow in response_arrows
            ]
        )

        self.play(
            LaggedStart(
                *[Create(arrow) for arrow in request_arrows],
                *[Write(label) for label in request_labels],
                lag_ratio=0.2,
            )
        )
        self.wait(0.5)
        self.play(
            LaggedStart(
                *[Create(arrow) for arrow in response_arrows],
                *[Write(label) for label in response_labels],
                lag_ratio=0.2,
            )
        )
        self.wait(0.5)
        self.play(Indicate(api_box, color=YELLOW, scale_factor=1.1))

        summary = Text(
            "An API carries requests and responses between apps.", font_size=32
        )
        summary.to_edge(DOWN, buff=0.8)
        self.play(Write(summary))
        self.wait(2)
