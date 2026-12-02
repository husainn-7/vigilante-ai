import csv
import json
import math
from pathlib import Path

from simulation.monte_carlo import MonteCarloEngine


class ExperimentEngine:

    def __init__(self, trials=100, seed=42):

        self.trials = trials
        self.seed = seed

        self.results = []
        self.trial_results = []

    @staticmethod
    def confidence_interval(successes, total):

        z = 1.96
        p = successes / total

        denominator = 1 + z ** 2 / total

        center = (
            p + z ** 2 / (2 * total)
        ) / denominator

        margin = (
            z * math.sqrt(
                p * (1 - p) / total
                + z ** 2 / (4 * total ** 2)
            )
        ) / denominator

        return (
            round(max(0, center - margin) * 100, 2),
            round(min(1, center + margin) * 100, 2)
        )

    def run_scenario(self, name, **parameters):

        print("\n" + "=" * 60)
        print(f"SCENARIO: {name}")
        print("=" * 60)

        engine = MonteCarloEngine(
            trials=self.trials,
            seed=self.seed,
            **parameters
        )

        report = engine.run()

        lower, upper = self.confidence_interval(
            report["successful_trials"],
            report["total_trials"]
        )

        result = {
            "scenario": name,
            **parameters,
            **report,
            "confidence_lower": lower,
            "confidence_upper": upper
        }

        self.results.append(result)

        for trial in engine.results:

            self.trial_results.append({
                "scenario": name,
                **trial
            })

        print(
            f"Success rate: "
            f"{report['mission_success_probability']}%"
        )

        print(
            f"95% confidence interval: "
            f"{lower}% - {upper}%"
        )

        return result

    def run_all(self):

        self.results = []
        self.trial_results = []

        scenarios = [
            ("Static Baseline", 10, 0.15, False, 5),
            ("Adaptive Baseline", 10, 0.15, True, 5),
            ("Low Population", 5, 0.15, True, 5),
            ("High Population", 20, 0.15, True, 5),
            ("Extreme Population", 40, 0.15, True, 5),
            ("Low Complexity", 10, 0.05, True, 5),
            ("High Complexity", 10, 0.30, True, 5),
            ("Frequent Disruptions", 10, 0.15, True, 2)
        ]

        for name, agents, density, dynamic, interval in scenarios:

            self.run_scenario(
                name,
                agent_count=agents,
                obstacle_density=density,
                dynamic=dynamic,
                event_interval=interval,
                max_ticks=300
            )

        return self.results

    def export_results(self):

        directory = Path("data/experiments")

        directory.mkdir(
            parents=True,
            exist_ok=True
        )

        json_path = directory / "experiment_report.json"

        with json_path.open("w", encoding="utf-8") as file:

            json.dump(
                self.results,
                file,
                indent=4
            )

        trials_path = directory / "trial_results.json"

        with trials_path.open("w", encoding="utf-8") as file:

            json.dump(
                self.trial_results,
                file,
                indent=4
            )

        csv_path = directory / "experiment_report.csv"

        if self.results:

            with csv_path.open(
                "w",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.DictWriter(
                    file,
                    fieldnames=list(self.results[0].keys())
                )

                writer.writeheader()
                writer.writerows(self.results)

        print("\nRESULTS EXPORTED")

        print(json_path)
        print(trials_path)
        print(csv_path)

    def print_summary(self):

        print("\n" + "=" * 90)
        print("VIGILANTE AI - COMPARATIVE INTELLIGENCE REPORT")
        print("=" * 90)

        print(
            f"{'SCENARIO':<24}"
            f"{'SUCCESS':>10}"
            f"{'COMPLETION':>13}"
            f"{'AVG TICKS':>12}"
            f"{'REPLANS':>12}"
        )

        print("-" * 90)

        for result in self.results:

            print(
                f"{result['scenario']:<24}"
                f"{result['mission_success_probability']:>9.2f}%"
                f"{result['average_completion']:>12.2f}%"
                f"{result['average_ticks_all_trials']:>12.2f}"
                f"{result['average_replans']:>12.2f}"
            )