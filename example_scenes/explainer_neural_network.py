#!/usr/bin/env python

"""Animated explainer video: "How a Neural Network Learns".

A self-contained Manim Community scene. It uses Text mobjects instead of
Tex, so no LaTeX installation is required.

Render a high-quality video with:

    manim -pqh example_scenes/explainer_neural_network.py HowNeuralNetworkLearns

Use -ql for a fast low-quality preview, -s to save only the last frame,
or -n <number> to skip ahead to the nth animation of the scene.
"""

from manim import *

INPUT_COLOR = BLUE
HIDDEN_COLOR = TEAL
OUTPUT_COLOR = ORANGE
EDGE_COLOR = GRAY
DATA_COLOR = YELLOW
ERROR_COLOR = RED
SUCCESS_COLOR = GREEN


def make_node(color):
    return Circle(radius=0.25, color=color, stroke_width=3).set_fill(color, opacity=0.2)


def make_dots(nodes, color=DATA_COLOR):
    return VGroup(*[Dot(radius=0.06, color=color).move_to(node) for node in nodes])


class HowNeuralNetworkLearns(Scene):
    """An animated explainer of how a neural network learns from its errors."""

    def construct(self):
        self.intro()
        network = self.build_network()
        self.forward_pass(network)
        self.measure_error(network)
        self.learn_from_error(network)
        self.repeat_until_accurate(network)
        self.outro()

    def show_header(self, text):
        new_header = Text(text, font_size=40).to_edge(UP)
        if getattr(self, "header", None) is None:
            self.header = new_header
            self.play(Write(self.header))
        else:
            self.play(Transform(self.header, new_header))

    def intro(self):
        title = Text("How a Neural Network Learns", font_size=64)
        subtitle = Text("an animated explainer", font_size=36, color=GRAY)
        VGroup(title, subtitle).arrange(DOWN, buff=0.5)
        self.play(Write(title))
        self.play(FadeIn(subtitle, shift=DOWN))
        self.wait(1.5)
        self.play(FadeOut(VGroup(title, subtitle), shift=UP))

    def build_network(self):
        self.show_header("A neural network")
        input_nodes = VGroup(*[make_node(INPUT_COLOR) for _ in range(3)])
        hidden_nodes = VGroup(*[make_node(HIDDEN_COLOR) for _ in range(4)])
        output_nodes = VGroup(*[make_node(OUTPUT_COLOR) for _ in range(2)])
        input_nodes.arrange(DOWN, buff=0.6).move_to(4 * LEFT + 0.5 * UP)
        hidden_nodes.arrange(DOWN, buff=0.6).move_to(0.5 * UP)
        output_nodes.arrange(DOWN, buff=0.6).move_to(4 * RIGHT + 0.5 * UP)

        edges = VGroup(
            *[Line(a, b) for a in input_nodes for b in hidden_nodes],
            *[Line(a, b) for a in hidden_nodes for b in output_nodes],
        ).set_stroke(color=EDGE_COLOR, width=2, opacity=0.6)

        labels = VGroup(
            Text("Input", font_size=28, color=INPUT_COLOR),
            Text("Hidden", font_size=28, color=HIDDEN_COLOR),
            Text("Output", font_size=28, color=OUTPUT_COLOR),
        )
        for label, nodes in zip(
            labels, (input_nodes, hidden_nodes, output_nodes), strict=True
        ):
            label.move_to([nodes.get_center()[0], -2.2, 0])

        self.play(Create(edges, lag_ratio=0.05), run_time=2)
        self.play(
            LaggedStart(
                *[GrowFromCenter(node) for node in input_nodes],
                *[GrowFromCenter(node) for node in hidden_nodes],
                *[GrowFromCenter(node) for node in output_nodes],
                lag_ratio=0.1,
            )
        )
        self.play(
            LaggedStart(
                *[FadeIn(label, shift=DOWN) for label in labels],
                lag_ratio=0.2,
            )
        )
        self.wait(0.5)
        return {
            "input": input_nodes,
            "hidden": hidden_nodes,
            "output": output_nodes,
            "edges": edges,
        }

    def forward_pass(self, network):
        self.show_header("1. Data flows forward")
        input_nodes = network["input"]
        hidden_nodes = network["hidden"]
        output_nodes = network["output"]

        dots = make_dots(input_nodes)
        self.play(LaggedStart(*[FadeIn(dot) for dot in dots], lag_ratio=0.2))
        self.play(
            LaggedStart(
                *[dot.animate.move_to(hidden_nodes[i]) for i, dot in enumerate(dots)],
                lag_ratio=0.2,
            ),
            run_time=2,
        )
        self.play(
            LaggedStart(
                *[
                    dot.animate.move_to(output_nodes[i % len(output_nodes)])
                    for i, dot in enumerate(dots)
                ],
                lag_ratio=0.2,
            ),
            run_time=2,
        )
        self.play(FadeOut(dots))
        self.play(
            LaggedStart(
                *[Indicate(node, color=DATA_COLOR) for node in output_nodes],
                lag_ratio=0.3,
            )
        )
        self.wait(0.5)

    def measure_error(self, network):
        self.show_header("2. Measure the error")
        prediction = Text("Prediction: 70%", font_size=32)
        actual = Text("Actual: 90%", font_size=32)
        loss_label = Text("Loss:", font_size=32, color=ERROR_COLOR)
        loss_value = DecimalNumber(20, num_decimal_places=0, color=ERROR_COLOR)
        loss_group = VGroup(loss_label, loss_value).arrange(RIGHT, buff=0.2)
        scoreboard = VGroup(prediction, actual, loss_group).arrange(RIGHT, buff=1.2)
        scoreboard.to_edge(DOWN, buff=0.4)

        self.play(Write(prediction))
        self.play(Write(actual))
        self.play(Write(loss_group))
        self.play(Indicate(loss_group, color=ERROR_COLOR, scale_factor=1.2))
        self.wait(0.5)
        network["scoreboard"] = scoreboard
        network["loss_group"] = loss_group
        network["loss_label"] = loss_label
        network["loss_value"] = loss_value

    def learn_from_error(self, network):
        self.show_header("3. Backpropagation adjusts the weights")
        edges = network["edges"]
        self.play(
            edges.animate.set_stroke(color=ERROR_COLOR, width=3, opacity=0.9),
            run_time=1,
        )
        self.play(
            edges.animate.set_stroke(color=SUCCESS_COLOR, width=4, opacity=0.9),
            run_time=1,
        )

        self.play(
            network["loss_label"].animate.set_color(SUCCESS_COLOR),
            network["loss_value"].animate.set_color(SUCCESS_COLOR),
        )
        tracker = ValueTracker(20)
        loss_value = network["loss_value"]

        def update_loss(mob):
            mob.set_value(tracker.get_value())

        loss_value.add_updater(update_loss)
        self.play(tracker.animate.set_value(2), run_time=2)
        loss_value.clear_updaters()
        self.wait(0.5)

    def repeat_until_accurate(self, network):
        self.show_header("4. Repeat until accurate")
        self.play(FadeOut(network["scoreboard"]))

        note = Text("(thousands of times per second)", font_size=28, color=GRAY)
        note.next_to(self.header, DOWN, buff=0.3)
        self.play(FadeIn(note, shift=DOWN))

        accuracy_label = Text("Accuracy:", font_size=32, color=SUCCESS_COLOR)
        accuracy_value = DecimalNumber(70, num_decimal_places=0, color=SUCCESS_COLOR)
        accuracy_group = VGroup(accuracy_label, accuracy_value).arrange(RIGHT, buff=0.2)
        accuracy_group.to_edge(DOWN, buff=0.4)
        self.play(Write(accuracy_group))

        tracker = ValueTracker(70)

        def update_accuracy(mob):
            mob.set_value(tracker.get_value())

        accuracy_value.add_updater(update_accuracy)
        self.play(tracker.animate.set_value(99), run_time=3, rate_func=linear)
        accuracy_value.clear_updaters()
        self.play(Indicate(accuracy_group, color=SUCCESS_COLOR, scale_factor=1.2))
        self.wait(0.5)

    def outro(self):
        self.play(
            *[
                FadeOut(mob, shift=UP)
                for mob in self.mobjects
                if isinstance(mob, VMobject)
            ]
        )
        final = Text("That's how neural networks learn!", font_size=48)
        recipe = Text(
            "data → predict → measure → adjust → repeat",
            font_size=32,
            color=GRAY,
        )
        VGroup(final, recipe).arrange(DOWN, buff=0.5)
        self.play(Write(final))
        self.play(FadeIn(recipe, shift=DOWN))
        self.wait(2)
