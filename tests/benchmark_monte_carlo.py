from simulation.monte_carlo import MonteCarloEngine


def main():

    print("=" * 65)
    print("VIGILANTE AI - MONTE CARLO PREDICTIVE INTELLIGENCE")
    print("=" * 65)

    engine = MonteCarloEngine(
        trials=100,
        agent_count=10,
        obstacle_density=0.15,
        max_ticks=300,
        event_interval=5,
        seed=42,
        dynamic=True
    )

    print("\nEXPERIMENT CONFIGURATION")
    print("Trials: 100")
    print("Agents per trial: 10")
    print("Obstacle density: 15%")
    print("Maximum ticks: 300")
    print("Environmental event interval: 5 ticks")

    print("\nRUNNING MONTE CARLO SIMULATION...\n")

    report = engine.run()

    print("\nPREDICTIVE INTELLIGENCE REPORT")
    print("-" * 65)

    for key, value in report.items():

        print(f"{key}: {value}")

    print("\nMISSION OUTCOME ANALYSIS")

    probability = report[
        "mission_success_probability"
    ]

    print(
        f"Estimated mission success probability: "
        f"{probability}%"
    )

    print("\nMonte Carlo experiment completed.")


if __name__ == "__main__":
    main()