"""Built-in Tech & AI explainer scene: "What Is an API?"."""

from manim import *


def make_box(label, color):
    box = RoundedRectangle(width=3, height=1.2, corner_radius=0.15, color=color)
    box.set_fill(color, opacity=0.15)
    text = Text(label, font_size=32).move_to(box)
    return VGroup(box, text)


class WhatIsAnAPI(Scene):
    """A complete short-form explanation of APIs, capped at 60 seconds."""

    def construct(self):
        title = Text("What Is an API?", font_size=54)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        full_form = Text("API = Application Programming Interface", font_size=40)
        definition = Text("A messenger between apps", font_size=32, color=GRAY)
        intro = VGroup(full_form, definition).arrange(DOWN, buff=0.4)
        self.play(Write(full_form))
        self.play(FadeIn(definition, shift=DOWN))
        self.wait(2)
        self.play(FadeOut(intro))

        app_box = make_box("Your App", BLUE)
        api_box = make_box("API", YELLOW)
        server_box = make_box("Server", GREEN)
        boxes = VGroup(app_box, api_box, server_box).arrange(RIGHT, buff=1.2)
        boxes.move_to(UP)
        self.play(LaggedStart(*[FadeIn(box, shift=UP) for box in boxes], lag_ratio=0.3))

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
        request_text = Text("Request: today's weather", font_size=28, color=BLUE)
        request_text.next_to(boxes, DOWN, buff=0.6)
        response_text = Text("Response: 72° and sunny", font_size=28, color=GREEN)
        response_text.next_to(request_text, DOWN, buff=0.3)
        diagram = VGroup(
            boxes, request_arrows, response_arrows, request_text, response_text
        )

        self.play(
            LaggedStart(*[Create(arrow) for arrow in request_arrows], lag_ratio=0.2)
        )
        self.play(Write(request_text))
        self.wait(1)
        self.play(
            LaggedStart(*[Create(arrow) for arrow in response_arrows], lag_ratio=0.2)
        )
        self.play(Write(response_text))
        self.wait(1.5)
        self.play(FadeOut(diagram))

        methods_header = Text("HTTP methods", font_size=36)
        methods = VGroup(
            Text("GET  -  read data", font_size=32, color=BLUE),
            Text("POST  -  create data", font_size=32, color=GREEN),
            Text("PUT  -  update data", font_size=32, color=YELLOW),
            Text("DELETE  -  remove data", font_size=32, color=RED),
        ).arrange(DOWN, buff=0.25)
        methods_group = VGroup(methods_header, methods).arrange(DOWN, buff=0.5)
        self.play(Write(methods_header))
        self.play(
            LaggedStart(*[FadeIn(m, shift=RIGHT) for m in methods], lag_ratio=0.15)
        )
        self.wait(2)
        self.play(FadeOut(methods_group))

        codes_header = Text("Responses include status codes", font_size=36)
        codes = VGroup(
            Text("200 OK", font_size=32, color=GREEN),
            Text("404 Not Found", font_size=32, color=RED),
            Text("401 Unauthorized", font_size=32, color=ORANGE),
        ).arrange(RIGHT, buff=0.5)
        json_line = Text("Data travels as JSON", font_size=32, color=GRAY)
        codes_group = VGroup(codes_header, codes, json_line).arrange(DOWN, buff=0.5)
        self.play(Write(codes_header))
        self.play(
            LaggedStart(*[FadeIn(code, shift=UP) for code in codes], lag_ratio=0.2)
        )
        self.play(FadeIn(json_line, shift=DOWN))
        self.wait(2)
        self.play(FadeOut(codes_group))

        summary = VGroup(
            Text("Apps send requests through APIs.", font_size=40),
            Text("APIs deliver the responses back.", font_size=40, color=GRAY),
        ).arrange(DOWN, buff=0.4)
        self.play(Write(summary[0]))
        self.play(FadeIn(summary[1], shift=DOWN))
        self.wait(3)
