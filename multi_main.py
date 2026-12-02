from dashboard.multi_renderer import MultiAgentRenderer


def main():

    print("=" * 55)
    print("VIGILANTE AI - MULTI-AGENT INTELLIGENCE")
    print("=" * 55)

    renderer = MultiAgentRenderer()

    renderer.run()

    print("\nSimulation terminated successfully.")


if __name__ == "__main__":
    main()