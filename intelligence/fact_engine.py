import json
from pathlib import Path


class FactEngine:

    def __init__(self):

        self.experiment_path = Path(
            "data/experiments/experiment_report.json"
        )

        self.learning_path = Path(
            "data/learning/evaluation_report.json"
        )

    @staticmethod
    def load_json(path):

        with path.open("r", encoding="utf-8") as file:

            return json.load(file)

    def experiments(self):

        return self.load_json(
            self.experiment_path
        )

    def learning(self):

        return self.load_json(
            self.learning_path
        )

    def get_scenario(self, name):

        for scenario in self.experiments():

            if scenario["scenario"].lower() == name.lower():

                return scenario

        raise ValueError(
            f"Scenario not found: {name}"
        )

    def format_scenario(self, scenario):

        return (
            f"{scenario['scenario']}\n"
            f"Agents: {scenario['agent_count']}\n"
            f"Obstacle density: "
            f"{scenario['obstacle_density'] * 100:.0f}%\n"
            f"Trials: {scenario['total_trials']}\n"
            f"Mission success: "
            f"{scenario['mission_success_probability']}%\n"
            f"Average agent completion: "
            f"{scenario['average_completion']}%\n"
            f"Average ticks: "
            f"{scenario['average_ticks_all_trials']}\n"
            f"Average replans: "
            f"{scenario['average_replans']}\n"
            f"95% confidence interval: "
            f"{scenario['confidence_lower']}% - "
            f"{scenario['confidence_upper']}%"
        )

    def rank_scenarios(self):

        return sorted(
            self.experiments(),
            key=lambda scenario: (
                scenario["mission_success_probability"],
                scenario["average_completion"]
            ),
            reverse=True
        )

    def compare(self, first, second):

        a = self.get_scenario(first)
        b = self.get_scenario(second)

        success_difference = (
            b["mission_success_probability"]
            - a["mission_success_probability"]
        )

        tick_difference = (
            b["average_ticks_all_trials"]
            - a["average_ticks_all_trials"]
        )

        replan_difference = (
            b["average_replans"]
            - a["average_replans"]
        )

        return (
            self.format_scenario(a)
            + "\n\n"
            + self.format_scenario(b)
            + "\n\nDIFFERENCES (SECOND - FIRST)\n"
            + f"Mission success: "
              f"{success_difference:+.2f} percentage points\n"
            + f"Average ticks: {tick_difference:+.2f}\n"
            + f"Average replans: {replan_difference:+.2f}"
        )

    def learning_summary(self):

        data = self.learning()

        return (
            "REINFORCEMENT LEARNING\n"
            "Algorithm: Tabular Q-learning\n"
            "Training environment: Fixed 10x10 grid\n"
            "Training population: One agent\n"
            f"Evaluation trials: "
            f"{data['evaluation_trials']}\n"
            f"Success rate: {data['success_rate']}%\n"
            f"Average successful steps: "
            f"{data['average_successful_steps']}\n"
            f"A* optimal steps: "
            f"{data['astar_optimal_steps']}\n"
            f"Path efficiency: "
            f"{data['path_efficiency_percentage']}%\n"
            "Generalisation to unseen maps: Not tested\n"
            "Multi-agent RL: Not implemented\n"
            "Dynamic RL environments: Not evaluated"
        )

    def full_report(self):

        scenarios = self.rank_scenarios()

        total_trials = sum(
            s["total_trials"] for s in scenarios
        )

        successful = sum(
            s["successful_trials"] for s in scenarios
        )

        instances = sum(
            s["total_trials"] * s["agent_count"]
            for s in scenarios
        )

        lines = [
            "VIGILANTE VERIFIED EXPERIMENTAL REPORT",
            "=" * 50,
            f"Scenarios: {len(scenarios)}",
            f"Total trials: {total_trials}",
            f"Agent instances: {instances}",
            f"Successful missions: {successful}",
            f"Failed missions: {total_trials - successful}",
            f"Combined success rate: "
            f"{successful / total_trials * 100:.2f}%",
            "",
            "SCENARIO RANKING"
        ]

        for index, scenario in enumerate(scenarios, 1):

            lines.append(
                f"{index}. {scenario['scenario']} | "
                f"{scenario['mission_success_probability']}%"
            )

        lines.extend([
            "",
            "HIGHEST OBSERVED RELIABILITY",
            self.format_scenario(scenarios[0]),
            "",
            "LOWEST OBSERVED RELIABILITY",
            self.format_scenario(scenarios[-1]),
            "",
            self.learning_summary()
        ])

        return "\n".join(lines)