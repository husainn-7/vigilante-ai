from analytics.experiment_engine import ExperimentEngine


def main():

    print("=" * 65)
    print("VIGILANTE AI - COMPARATIVE PREDICTIVE INTELLIGENCE")
    print("=" * 65)

    engine = ExperimentEngine(
        trials=100,
        seed=42
    )

    engine.run_all()

    engine.print_summary()

    engine.export_results()

    print("\nAll experiments completed successfully.")


if __name__ == "__main__":
    main()