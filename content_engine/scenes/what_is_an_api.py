"""Built-in Tech & AI explainer scene: "What Is an API?"."""

from manim import *


def make_panel(label, color, width=3.0, height=1.2, font_size=28):
    box = RoundedRectangle(width=width, height=height, corner_radius=0.12, color=color)
    box.set_fill(color, opacity=0.12)
    box.set_stroke(color, width=2)
    text = Text(label, font_size=font_size).move_to(box)
    return VGroup(box, text)


def make_dots(start, color, count=3):
    return VGroup(*[Dot(radius=0.06, color=color).move_to(start) for _ in range(count)])


class WhatIsAnAPI(Scene):
    """A complete explanation of APIs with live data flow between systems."""

    def construct(self):
        title = Text("What Is an API?", font_size=48)
        title.to_edge(UP)
        accent = Line(title.get_left(), title.get_right(), color=YELLOW, stroke_width=3)
        accent.next_to(title, DOWN, buff=0.15)
        self.play(Write(title), Create(accent))
        self.wait(0.5)

        full_form = Text("API = Application Programming Interface", font_size=38)
        definition = Text("A messenger between apps", font_size=30, color=GRAY)
        intro = VGroup(full_form, definition).arrange(DOWN, buff=0.4)
        self.play(Write(full_form))
        self.play(FadeIn(definition, shift=DOWN))
        self.wait(2)
        self.play(FadeOut(intro))

        app_panel = make_panel("Your App", BLUE)
        api_panel = make_panel("API", YELLOW)
        server_panel = make_panel("Server", GREEN)
        panels = VGroup(app_panel, api_panel, server_panel).arrange(RIGHT, buff=1.4)
        panels.move_to(UP * 1.2)
        self.play(
            LaggedStart(*[FadeIn(panel, shift=UP) for panel in panels], lag_ratio=0.3)
        )

        app_c = app_panel.get_center()
        api_c = api_panel.get_center()
        server_c = server_panel.get_center()
        edge = 1.5
        request_start = app_c + RIGHT * edge + UP * 0.3
        request_mid = api_c + LEFT * edge + UP * 0.3
        request_end = api_c + RIGHT * edge + UP * 0.3
        request_finish = server_c + LEFT * edge + UP * 0.3
        response_start = server_c + LEFT * edge + DOWN * 0.3
        response_mid = api_c + RIGHT * edge + DOWN * 0.3
        response_end = api_c + LEFT * edge + DOWN * 0.3
        response_finish = app_c + RIGHT * edge + DOWN * 0.3

        request_arrows = VGroup(
            Arrow(request_start, request_mid, buff=0, color=BLUE),
            Arrow(request_end, request_finish, buff=0, color=BLUE),
        )
        response_arrows = VGroup(
            Arrow(response_start, response_mid, buff=0, color=GREEN),
            Arrow(response_end, response_finish, buff=0, color=GREEN),
        )
        self.play(LaggedStart(*[Create(a) for a in request_arrows], lag_ratio=0.2))
        request_label = Text("request: weather data", font_size=24, color=BLUE)
        request_label.next_to(request_arrows[0], UP, buff=0.15)
        self.play(Write(request_label))

        dots = make_dots(request_start, BLUE)
        self.flow_segment(dots, request_start, request_mid, 1.5)
        self.play(FadeOut(dots), run_time=0.3)
        dots = make_dots(request_end, BLUE)
        self.flow_segment(dots, request_end, request_finish, 1.5)
        self.play(FadeOut(dots), run_time=0.3)

        self.play(LaggedStart(*[Create(a) for a in response_arrows], lag_ratio=0.2))
        response_label = Text("response: 72° and sunny", font_size=24, color=GREEN)
        response_label.next_to(response_arrows[0], DOWN, buff=0.15)
        self.play(Write(response_label))
        dots = make_dots(response_start, GREEN)
        self.flow_segment(dots, response_start, response_mid, 1.5)
        self.play(FadeOut(dots), run_time=0.3)
        dots = make_dots(response_end, GREEN)
        self.flow_segment(dots, response_end, response_finish, 1.5)
        self.play(FadeOut(dots), run_time=0.3)

        payload = make_panel('{"temp": 72}', GREEN, width=2.4, height=0.7, font_size=22)
        payload.next_to(app_panel, DOWN, buff=0.6)
        self.play(FadeIn(payload, shift=UP))
        self.wait(1)
        diagram = VGroup(
            panels,
            request_arrows,
            response_arrows,
            request_label,
            response_label,
            payload,
        )
        self.play(FadeOut(diagram))

        def method_card(method, action, color):
            name = Text(method, font_size=30, color=color)
            description = Text(action, font_size=24, color=GRAY)
            return VGroup(name, description).arrange(DOWN, buff=0.15)

        cards = VGroup(
            method_card("GET", "read data", BLUE),
            method_card("POST", "create data", GREEN),
            method_card("PUT", "update data", YELLOW),
            method_card("DELETE", "remove data", RED),
        ).arrange(RIGHT, buff=0.8)
        methods_header = Text("HTTP methods", font_size=36)
        methods_group = VGroup(methods_header, cards).arrange(DOWN, buff=0.6)
        self.play(Write(methods_header))
        self.play(
            LaggedStart(*[FadeIn(card, shift=UP) for card in cards], lag_ratio=0.2)
        )
        self.wait(2)
        self.play(FadeOut(methods_group))

        codes_header = Text("Responses include status codes", font_size=36)
        codes = VGroup(
            Text("200 OK", font_size=30, color=GREEN),
            Text("404 Not Found", font_size=30, color=RED),
            Text("401 Unauthorized", font_size=30, color=ORANGE),
        ).arrange(RIGHT, buff=0.5)
        json_line = Text("Data travels as JSON", font_size=30, color=GRAY)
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

    def flow_segment(self, dots, start, end, seconds, speed=0.6):
        """Animate dots flowing from start to end over the given seconds."""
        clock = ValueTracker(0)
        self.add(clock)
        for index, dot in enumerate(dots):
            phase = index / len(dots)

            def updater(mob, phase=phase):
                t = (clock.get_value() * speed + phase) % 1.0
                mob.move_to(start + (end - start) * t)

            dot.add_updater(updater)
        self.add(dots)
        self.play(clock.animate.set_value(seconds), run_time=seconds, rate_func=linear)
        for dot in dots:
            dot.clear_updaters()
        clock.clear_updaters()
        self.remove(clock)
