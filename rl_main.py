from dashboard.rl_renderer import RLRenderer


def main():

    print("=" * 60)
    print("VIGILANTE AI - REINFORCEMENT LEARNING LAB")
    print("=" * 60)

    renderer = RLRenderer()

    renderer.run()

    print("\nRL simulation terminated successfully.")


if __name__ == "__main__":
    main()