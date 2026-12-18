"""Built-in Tech & AI explainer scene: "What Is an API?"."""

from manim import *
from manim.utils.rate_functions import ease_out_back


def make_laptop(color):
    screen = Rectangle(width=0.5, height=0.34, color=color, stroke_width=2)
    screen.set_fill(color, opacity=0.2)
    base = Line(
        [screen.get_left()[0] - 0.08, screen.get_bottom()[1] - 0.06, 0],
        [screen.get_right()[0] + 0.08, screen.get_bottom()[1] - 0.06, 0],
        color=color,
        stroke_width=2,
    )
    return VGroup(screen, base)


def make_bowtie(color):
    left = Polygon([-0.2, 0.12, 0], [-0.2, -0.12, 0], [0, 0, 0], color=color)
    right = Polygon([0.2, 0.12, 0], [0.2, -0.12, 0], [0, 0, 0], color=color)
    knot = Dot(radius=0.035, color=color)
    return VGroup(left, right, knot).set_fill(color, opacity=0.85)


def make_pot(color):
    body = Rectangle(width=0.5, height=0.3, color=color, stroke_width=2)
    body.set_fill(color, opacity=0.2)
    lid = Line(body.get_top() + LEFT * 0.3, body.get_top() + RIGHT * 0.3, color=color)
    steam_left = Line([-0.1, 0.25, 0], [-0.16, 0.42, 0], color=color, stroke_width=2)
    steam_right = Line([0.1, 0.25, 0], [0.16, 0.42, 0], color=color, stroke_width=2)
    return VGroup(body, lid, steam_left, steam_right)


def make_panel(label, icon, color, width=3.4, height=1.6):
    box = RoundedRectangle(width=width, height=height, corner_radius=0.12, color=color)
    box.set_fill(color, opacity=0.12)
    box.set_stroke(color, width=2)
    text = Text(label, font_size=24)
    content = VGroup(icon, text).arrange(DOWN, buff=0.15)
    content.move_to(box)
    return VGroup(box, content)


def make_packets(start, color, count=3):
    return VGroup(
        *[
            Rectangle(width=0.16, height=0.12, color=color, stroke_width=0)
            .set_fill(color, opacity=0.9)
            .move_to(start)
            for _ in range(count)
        ]
    )


class WhatIsAnAPI(Scene):
    """A complete explanation of APIs, explained like a restaurant."""

    def construct(self):
        title = Text("What Is an API?", font_size=48)
        title.to_edge(UP)
        self.play(AddTextLetterByLetter(title))
        accent = Line(title.get_left(), title.get_right(), color=YELLOW, stroke_width=3)
        accent.next_to(title, DOWN, buff=0.15)
        self.play(Create(accent))

        full_form = Text("API = Application Programming Interface", font_size=38)
        definition = Text("A messenger between apps", font_size=30, color=GRAY)
        intro = VGroup(full_form, definition).arrange(DOWN, buff=0.4)
        self.play(Write(full_form))
        self.play(FadeIn(definition, shift=DOWN))
        self.wait(1.5)
        self.play(FadeOut(intro))

        app_panel = make_panel("You (the App)", make_laptop(BLUE), BLUE)
        api_panel = make_panel("API (the Waiter)", make_bowtie(YELLOW), YELLOW)
        server_panel = make_panel("Server (the Kitchen)", make_pot(GREEN), GREEN)
        panels = VGroup(app_panel, api_panel, server_panel).arrange(RIGHT, buff=1.2)
        panels.move_to(UP * 1.2)
        self.play(
            LaggedStart(
                *[GrowFromCenter(panel, rate_func=ease_out_back) for panel in panels],
                lag_ratio=0.3,
            )
        )

        app_c = app_panel.get_center()
        api_c = api_panel.get_center()
        server_c = server_panel.get_center()
        edge = 1.7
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
        request_label = Text("order: today's weather", font_size=24, color=BLUE)
        request_label.next_to(request_arrows[0], UP, buff=0.15)
        self.play(Write(request_label))

        packets = make_packets(request_start, BLUE)
        self.flow_segment(packets, request_start, request_mid, 1.5)
        self.play(FadeOut(packets), run_time=0.3)
        packets = make_packets(request_end, BLUE)
        self.flow_segment(packets, request_end, request_finish, 1.5)
        self.play(FadeOut(packets), run_time=0.3)

        self.play(LaggedStart(*[Create(a) for a in response_arrows], lag_ratio=0.2))
        response_label = Text("response: 72° and sunny", font_size=24, color=GREEN)
        response_label.next_to(response_arrows[0], DOWN, buff=0.15)
        self.play(Write(response_label))
        packets = make_packets(response_start, GREEN)
        self.flow_segment(packets, response_start, response_mid, 1.5)
        self.play(FadeOut(packets), run_time=0.3)
        packets = make_packets(response_end, GREEN)
        self.flow_segment(packets, response_end, response_finish, 1.5)
        self.play(FadeOut(packets), run_time=0.3)

        payload_box = RoundedRectangle(
            width=2.4, height=0.7, corner_radius=0.1, color=GREEN
        )
        payload_box.set_fill(GREEN, opacity=0.15)
        payload_text = Text('{"temp": 72}', font_size=22, color=GREEN)
        payload_text.move_to(payload_box)
        payload = VGroup(payload_box, payload_text)
        payload.next_to(app_panel, DOWN, buff=0.6)
        self.play(FadeIn(payload, shift=UP, rate_func=ease_out_back))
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
            method_card("GET", "read the menu", BLUE),
            method_card("POST", "place an order", GREEN),
            method_card("PUT", "change the order", YELLOW),
            method_card("DELETE", "cancel the order", RED),
        ).arrange(RIGHT, buff=0.6)
        methods_header = Text("HTTP methods = menu options", font_size=36)
        methods_group = VGroup(methods_header, cards).arrange(DOWN, buff=0.6)
        self.play(Write(methods_header))
        self.play(
            LaggedStart(
                *[GrowFromCenter(card, rate_func=ease_out_back) for card in cards],
                lag_ratio=0.2,
            )
        )
        self.wait(2)
        self.play(FadeOut(methods_group))

        codes_header = Text("Status codes, decoded", font_size=36)
        codes = VGroup(
            Text("200 OK - food is here", font_size=28, color=GREEN),
            Text("404 Not Found - this dish doesn't exist", font_size=28, color=RED),
            Text("401 Unauthorized - show your ID", font_size=28, color=ORANGE),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        json_line = Text(
            "Data travels as JSON - basically the receipt", font_size=28, color=GRAY
        )
        codes_group = VGroup(codes_header, codes, json_line).arrange(DOWN, buff=0.5)
        self.play(Write(codes_header))
        self.play(
            LaggedStart(*[FadeIn(code, shift=RIGHT) for code in codes], lag_ratio=0.2)
        )
        self.play(FadeIn(json_line, shift=DOWN))
        self.wait(2)
        self.play(FadeOut(codes_group))

        summary = VGroup(
            Text("APIs are just waiters for software.", font_size=40),
            Text(
                "Apps send requests. APIs deliver responses.", font_size=32, color=GRAY
            ),
        ).arrange(DOWN, buff=0.4)
        self.play(Write(summary[0]))
        self.play(FadeIn(summary[1], shift=DOWN))
        self.wait(3)

    def flow_segment(self, packets, start, end, seconds, speed=0.6):
        """Animate packets flowing from start to end over the given seconds."""
        clock = ValueTracker(0)
        self.add(clock)
        for index, packet in enumerate(packets):
            phase = index / len(packets)

            def updater(mob, phase=phase):
                t = (clock.get_value() * speed + phase) % 1.0
                mob.move_to(start + (end - start) * t)

            packet.add_updater(updater)
        self.add(packets)
        self.play(clock.animate.set_value(seconds), run_time=seconds, rate_func=linear)
        for packet in packets:
            packet.clear_updaters()
        clock.clear_updaters()
        self.remove(clock)
