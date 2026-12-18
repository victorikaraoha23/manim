"""Built-in Tech & AI explainer scene: "How AI Learns from Data"."""

from manim import *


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


class HowAILearns(Scene):
    """A clean, playful explanation of neural network training."""

    def construct(self):
        title = Text("How AI Learns from Data", font_size=48)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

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
                *[GrowFromCenter(node) for node in input_nodes],
                *[GrowFromCenter(node) for node in hidden_nodes],
                *[GrowFromCenter(node) for node in output_nodes],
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
        self.wait(1)
        retry = Text("Guess: 2 + 2 = 4?", font_size=44)
        retry.move_to(UP * 0.5)
        self.play(Transform(wrong, retry))
        correct = Text("Correct!", font_size=56, color=GREEN)
        correct.move_to(UP * 0.5)
        self.play(Transform(retry, correct))
        self.wait(1)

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
