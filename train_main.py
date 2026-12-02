from learning.trainer import RLTrainer


def main():

    print("=" * 65)
    print("VIGILANTE AI - REINFORCEMENT LEARNING")
    print("=" * 65)

    trainer = RLTrainer(
        episodes=3000,
        max_steps=200
    )

    print("\nTRAINING CONFIGURATION")
    print("Algorithm: Tabular Q-learning")
    print("Episodes: 3000")
    print("Maximum steps per episode: 200")
    print("State space: 100 positions")
    print("Action space: 4 actions")

    print("\nTRAINING STARTED\n")

    trainer.train()

    print("\nTRAINING COMPLETED")

    report = trainer.evaluate(trials=100)

    print("\nREINFORCEMENT LEARNING REPORT")
    print("-" * 60)

    for key, value in report.items():

        print(f"{key}: {value}")

    trainer.save(report)

    print("\nTrained Q-table and reports saved.")
    print("Reinforcement learning completed.")


if __name__ == "__main__":
    main()