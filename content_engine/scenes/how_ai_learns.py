"""Built-in Tech & AI explainer scene: "How AI Learns from Data"."""

from manim import *
from manim.utils.rate_functions import ease_out_back


def make_node(color):
    node = Circle(radius=0.22, color=color, stroke_width=2)
    node.set_fill(color, opacity=0.25)
    return node


def make_packets(start, color, count=3):
    return VGroup(
        *[
            Rectangle(width=0.14, height=0.11, color=color, stroke_width=0)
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


class HowAILearns(Scene):
    """A game show about how AI learns, hosted by a robot."""

    def construct(self):
        title = Text("How AI Learns from Data", font_size=48)
        title.to_edge(UP)
        self.play(AddTextLetterByLetter(title))

        robot, eyes = make_robot()
        robot.scale(0.8).move_to([-5.4, -2.8, 0])
        self.play(GrowFromCenter(robot, rate_func=ease_out_back))
        self.host_says(robot, eyes, "Welcome to the guessing game! How does AI learn?")

        input_nodes = VGroup(*[make_node(BLUE) for _ in range(3)]).arrange(
            DOWN, buff=0.5
        )
        hidden_nodes = VGroup(*[make_node(TEAL) for _ in range(4)]).arrange(
            DOWN, buff=0.4
        )
        output_nodes = VGroup(*[make_node(GREEN) for _ in range(2)]).arrange(
            DOWN, buff=0.6
        )
        input_nodes.move_to(4 * LEFT + UP * 1.0)
        hidden_nodes.move_to(UP * 1.0)
        output_nodes.move_to(4 * RIGHT + UP * 1.0)
        edges = VGroup(
            *[Line(a, b) for a in input_nodes for b in hidden_nodes],
            *[Line(a, b) for a in hidden_nodes for b in output_nodes],
        ).set_stroke(color=GRAY, width=1.5, opacity=0.5)
        labels = VGroup(
            Text("data", font_size=24, color=BLUE),
            Text("network", font_size=24, color=TEAL),
            Text("prediction", font_size=24, color=GREEN),
        )
        for label, nodes in zip(
            labels, (input_nodes, hidden_nodes, output_nodes), strict=True
        ):
            label.next_to(nodes, DOWN, buff=0.4)
        self.play(Create(edges, lag_ratio=0.02), run_time=2)
        self.play(
            LaggedStart(
                *[
                    GrowFromCenter(node, rate_func=ease_out_back)
                    for node in input_nodes
                ],
                *[
                    GrowFromCenter(node, rate_func=ease_out_back)
                    for node in hidden_nodes
                ],
                *[
                    GrowFromCenter(node, rate_func=ease_out_back)
                    for node in output_nodes
                ],
                lag_ratio=0.05,
            )
        )
        self.play(LaggedStart(*[FadeIn(label) for label in labels], lag_ratio=0.2))

        batch_label = Text("batch of examples", font_size=24, color=BLUE)
        batch_label.next_to(input_nodes, UP, buff=0.4)
        self.play(FadeIn(batch_label))
        start = input_nodes[1].get_center()
        mid = hidden_nodes[1].get_center()
        end = output_nodes[0].get_center()
        packets = make_packets(start, YELLOW)
        self.flow_segment(packets, start, mid, 1.5)
        self.play(FadeOut(packets), run_time=0.3)
        packets = make_packets(mid, YELLOW)
        self.flow_segment(packets, mid, end, 1.5)
        self.play(FadeOut(packets), run_time=0.3)
        self.host_says(
            robot,
            eyes,
            "Batches of examples flow in, and the network makes a prediction.",
        )
        network = VGroup(
            edges, input_nodes, hidden_nodes, output_nodes, labels, batch_label
        )
        self.play(FadeOut(network))

        guess = Text("Guess: 2 + 2 = 3?", font_size=44)
        guess.move_to(UP * 0.5)
        self.play(Write(guess))
        self.wait(1)
        wrong = Text("Wrong!", font_size=56, color=RED)
        wrong.move_to(UP * 0.5)
        self.play(Transform(guess, wrong))
        self.play(Indicate(robot, color=RED))
        self.host_says(robot, eyes, "Wrong! So it nudges its weights and tries again.")

        retry = Text("Guess: 2 + 2 = 4?", font_size=44)
        retry.move_to(UP * 0.5)
        self.play(Transform(wrong, retry))
        correct = Text("Correct!", font_size=56, color=GREEN)
        correct.move_to(UP * 0.5)
        self.play(Transform(retry, correct))
        self.confetti(UP * 0.5)
        self.host_says(robot, eyes, "Right? Confetti time!")

        loss = ValueTracker(1.0)
        meter_anchor_x = -4.0
        meter_y = -1.8

        def make_meter():
            width = max(4.0 * loss.get_value(), 0.02)
            bar = Rectangle(width=width, height=0.3, color=RED)
            bar.set_fill(RED, opacity=0.6)
            bar.move_to([meter_anchor_x + width / 2, meter_y, 0])
            return bar

        meter_label = Text("wrong-o-meter", font_size=24, color=RED)
        meter_label.move_to([meter_anchor_x + 2.0, meter_y + 0.45, 0])
        meter = always_redraw(make_meter)
        self.play(FadeIn(meter_label))
        self.add(meter)
        fast_text = Text("thousands of guesses later...", font_size=32, color=YELLOW)
        fast_text.move_to(UP * 0.5)
        self.play(FadeOut(correct))
        self.play(FadeIn(fast_text))
        for target in (0.5, 0.25, 0.1):
            self.play(loss.animate.set_value(target), run_time=1.2)
        self.host_says(
            robot, eyes, "Guess, check, adjust, repeat. Or at least, that's the dream."
        )

        self.play(FadeOut(fast_text))
        self.remove(meter)
        self.play(FadeOut(meter_label))
        summary = VGroup(
            Text("AI learns by guessing, checking, and adjusting.", font_size=36),
            Text(
                "Thousands of tries later... it gets better.", font_size=32, color=GRAY
            ),
        ).arrange(DOWN, buff=0.4)
        summary.move_to(UP * 0.5)
        self.play(Write(summary[0]))
        self.play(FadeIn(summary[1], shift=DOWN))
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

    def confetti(self, center, count=24):
        """Burst colorful confetti from a point."""
        colors = [RED, BLUE, GREEN, YELLOW, TEAL, ORANGE]
        pieces = VGroup()
        velocities = []
        for index in range(count):
            color = colors[index % len(colors)]
            piece = Rectangle(width=0.08, height=0.16, color=color, stroke_width=0)
            piece.set_fill(color, opacity=0.9)
            piece.move_to(center)
            piece.rotate(index * 0.7)
            pieces.add(piece)
            angle = (index / count) * TAU
            velocities.append(
                np.array([np.cos(angle) * 3.0, np.sin(angle) * 3.0 + 2.0, 0])
            )
        clock = ValueTracker(0)
        self.add(clock)
        for piece, velocity in zip(pieces, velocities, strict=True):

            def updater(mob, velocity=velocity):
                t = clock.get_value()
                mob.move_to(center + velocity * t + [0, -3.0 * t * t, 0])
                mob.rotate(0.1)

            piece.add_updater(updater)
        self.add(pieces)
        self.play(clock.animate.set_value(2.0), run_time=2.0, rate_func=linear)
        self.play(FadeOut(pieces), run_time=0.5)
        clock.clear_updaters()
        self.remove(clock)
