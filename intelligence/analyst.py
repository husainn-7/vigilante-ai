import re
from pathlib import Path

from intelligence.llm_client import LocalLLM
from intelligence.fact_engine import FactEngine


class VigilanteAnalyst:

    def __init__(self):

        self.llm = LocalLLM()
        self.facts = FactEngine()

    def verified_report(self):

        return self.facts.full_report()

    def interpret(self, question, evidence):

        prompt = f"""
You are Vigilante's simulation analyst.

The following facts were calculated by Python.

VERIFIED FACTS:
{evidence}

QUESTION:
{question}

INSTRUCTIONS:
Explain the implications in at most three short
paragraphs.

Do not repeat or calculate numerical statistics.
Do not invent experimental findings.
Distinguish hypotheses from proven observations.
Do not confuse classical pathfinding with Q-learning.
Do not claim real-world validation.

If the evidence is insufficient, say so.
"""

        try:

            return self.llm.generate(prompt).strip()

        except RuntimeError as error:

            return f"Local AI interpretation unavailable: {error}"

    def analyze(self, question):

        query = question.lower()

        populations = {
            5: "Low Population",
            10: "Adaptive Baseline",
            20: "High Population",
            40: "Extreme Population"
        }

        numbers = [
            int(number)
            for number in re.findall(r"\b\d+\b", query)
        ]

        counts = list(dict.fromkeys(
            number for number in numbers
            if number in populations
        ))

        # Population comparison

        if (
            "compare" in query
            and "agent" in query
            and len(counts) >= 2
        ):

            evidence = self.facts.compare(
                populations[counts[0]],
                populations[counts[1]]
            )

        # Reinforcement learning

        elif (
            "q-learning" in query
            or "reinforcement learning" in query
        ):

            return self.facts.learning_summary()

        # Reliability ranking

        elif any(
            word in query
            for word in (
                "highest", "best", "most reliable"
            )
        ):

            scenario = self.facts.rank_scenarios()[0]

            return (
                "HIGHEST OBSERVED MISSION SUCCESS\n\n"
                + self.facts.format_scenario(scenario)
                + "\n\n"
                + "Observed success does not guarantee "
                  "future reliability."
            )

        # Obstacle density

        elif (
            "obstacle" in query
            or "complexity" in query
        ):

            evidence = self.facts.compare(
                "Low Complexity",
                "High Complexity"
            )

        # Replanning

        elif "replan" in query:

            scenarios = sorted(
                self.facts.experiments(),
                key=lambda s: s["average_replans"],
                reverse=True
            )

            evidence = "\n\n".join(
                self.facts.format_scenario(s)
                for s in scenarios[:3]
            )

        # General questions

        else:

            evidence = self.facts.full_report()

        interpretation = self.interpret(
            question,
            evidence
        )

        return (
            "VERIFIED EXPERIMENTAL FACTS\n"
            + "=" * 50
            + "\n"
            + evidence
            + "\n\nAI INTERPRETATION (UNVERIFIED)\n"
            + "=" * 50
            + "\n"
            + interpretation
        )

    def generate_report(self):

        evidence = self.facts.full_report()

        interpretation = self.interpret(
            "Explain the principal findings, "
            "limitations and possible improvements.",
            evidence
        )

        return (
            "# Vigilante Intelligence Report\n\n"
            + "## Verified Experimental Results\n\n"
            + evidence
            + "\n\n## AI Interpretation (Unverified)\n\n"
            + interpretation
        )

    def save_report(self, report):

        directory = Path("data/intelligence")

        directory.mkdir(
            parents=True,
            exist_ok=True
        )

        path = directory / "intelligence_report.md"

        path.write_text(
            report,
            encoding="utf-8"
        )

        return path