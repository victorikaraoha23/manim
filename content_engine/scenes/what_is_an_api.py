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


def make_robot(color=TEAL):
    body = RoundedRectangle(width=0.9, height=0.7, corner_radius=0.15, color=color)
    body.set_fill(color, opacity=0.25)
    head = Circle(radius=0.28, color=color, stroke_width=2)
    head.set_fill(color, opacity=0.25)
    head.next_to(body, UP, buff=0.08)
    antenna = Line(head.get_top(), head.get_top() + UP * 0.18, color=color)
    antenna_tip = Dot(radius=0.04, color=YELLOW).move_to(head.get_top() + UP * 0.2)
    eye_left = Dot(radius=0.04, color=color).move_to(
        head.get_center() + LEFT * 0.09 + UP * 0.04
    )
    eye_right = Dot(radius=0.04, color=color).move_to(
        head.get_center() + RIGHT * 0.09 + UP * 0.04
    )
    mouth = Line(
        head.get_center() + LEFT * 0.08 + DOWN * 0.1,
        head.get_center() + RIGHT * 0.08 + DOWN * 0.1,
        color=color,
    )
    eyes = VGroup(eye_left, eye_right)
    robot = VGroup(body, head, antenna, antenna_tip, eyes, mouth)
    return robot, eyes


def make_speech_bubble(text, font_size=26):
    label = Text(text, font_size=font_size, color=BLACK)
    box = RoundedRectangle(
        width=label.width + 0.5,
        height=label.height + 0.4,
        corner_radius=0.15,
        color=WHITE,
    )
    box.set_fill(WHITE, opacity=0.95)
    label.move_to(box)
    return VGroup(box, label)


class WhatIsAnAPI(Scene):
    """A fun story about APIs, hosted by a robot."""

    def construct(self):
        title = Text("What Is an API?", font_size=48)
        title.to_edge(UP)
        self.play(AddTextLetterByLetter(title))

        robot, eyes = make_robot()
        robot.scale(0.8).move_to([-5.4, -2.8, 0])
        self.play(GrowFromCenter(robot, rate_func=ease_out_back))
        self.host_says(
            robot, eyes, "Ever wondered how your weather app knows the forecast?"
        )

        full_form = Text("API = Application Programming Interface", font_size=38)
        full_form.move_to(UP * 0.5)
        self.play(Write(full_form))
        self.host_says(robot, eyes, "An API is like a waiter in a restaurant.")
        self.play(FadeOut(full_form))

        app_panel = make_panel("You (the App)", make_laptop(BLUE), BLUE)
        api_panel = make_panel("API (the Waiter)", make_bowtie(YELLOW), YELLOW)
        server_panel = make_panel("Server (the Kitchen)", make_pot(GREEN), GREEN)
        panels = VGroup(app_panel, api_panel, server_panel).arrange(RIGHT, buff=1.2)
        panels.move_to(UP * 1.5)
        self.play(
            LaggedStart(
                *[GrowFromCenter(panel, rate_func=ease_out_back) for panel in panels],
                lag_ratio=0.3,
            )
        )
        self.host_says(robot, eyes, "The app sends a request. Like ordering food!")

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
        self.host_says(
            robot, eyes, "The waiter carries it to the kitchen. That's the API!"
        )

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
        self.host_says(
            robot, eyes, "And the response comes back. Seventy two degrees and sunny!"
        )

        payload_box = RoundedRectangle(
            width=2.4, height=0.7, corner_radius=0.1, color=GREEN
        )
        payload_box.set_fill(GREEN, opacity=0.15)
        payload_text = Text('{"temp": 72}', font_size=22, color=GREEN)
        payload_text.move_to(payload_box)
        payload = VGroup(payload_box, payload_text)
        payload.next_to(app_panel, DOWN, buff=0.6)
        self.play(FadeIn(payload, shift=UP, rate_func=ease_out_back))
        self.host_says(
            robot, eyes, "The data comes back as JSON. Basically the receipt."
        )
        diagram = VGroup(
            panels,
            request_arrows,
            response_arrows,
            request_label,
            response_label,
            payload,
        )
        self.play(FadeOut(diagram))

        stamp = Text("404: we don't have that dish!", font_size=40, color=RED)
        stamp.move_to(UP * 0.5)
        self.play(GrowFromCenter(stamp, rate_func=ease_out_back))
        self.wait(1.5)
        self.play(FadeOut(stamp))
        stamp2 = Text("401: ID please!", font_size=40, color=ORANGE)
        stamp2.move_to(UP * 0.5)
        self.play(GrowFromCenter(stamp2, rate_func=ease_out_back))
        self.wait(1.5)
        self.play(FadeOut(stamp2))
        self.host_says(
            robot,
            eyes,
            "When the kitchen says no... that's a 404. ID please... that's a 401.",
        )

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
        self.host_says(
            robot,
            eyes,
            "Menu options: GET to read, POST to order, PUT to change, DELETE to cancel.",
        )
        self.play(FadeOut(methods_group))

        summary = VGroup(
            Text("APIs are just waiters for software.", font_size=40),
            Text(
                "Apps send requests. APIs deliver responses.", font_size=32, color=GRAY
            ),
        ).arrange(DOWN, buff=0.4)
        summary.move_to(UP * 0.5)
        self.play(Write(summary[0]))
        self.play(FadeIn(summary[1], shift=DOWN))
        self.host_says(robot, eyes, "Now you know!")
        self.wait(2)

    def host_says(self, robot, eyes, text, duration=2.5):
        """Make the robot host deliver a line in a speech bubble."""
        bubble = make_speech_bubble(text)
        bubble.move_to([0, -3.0, 0])
        self.play(GrowFromCenter(bubble, rate_func=ease_out_back), run_time=0.5)
        self.play(eyes.animate.scale([1, 0.1, 1]), run_time=0.08)
        self.play(eyes.animate.scale([1, 10, 1]), run_time=0.08)
        self.play(
            robot.animate.shift(UP * 0.08), rate_func=there_and_back, run_time=duration
        )
        self.play(FadeOut(bubble), run_time=0.3)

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
