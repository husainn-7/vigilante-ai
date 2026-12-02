from intelligence.analyst import VigilanteAnalyst


def main():

    print("=" * 65)
    print("VIGILANTE AI - HYBRID INTELLIGENCE ENGINE")
    print("=" * 65)

    analyst = VigilanteAnalyst()

    print("\nCommands:")
    print("/report - Generate analytical report")
    print("/facts  - Display verified statistics")
    print("/exit   - Exit intelligence engine")

    while True:

        try:

            question = input(
                "\nVIGILANTE > "
            ).strip()

            command = question.lower()

            if command in (
                "/exit", "exit", "quit", "/quit"
            ):

                break

            if not question:

                continue

            if command in ("/facts", "facts"):

                print(analyst.verified_report())
                continue

            print("\nAnalyzing experimental evidence...\n")

            if command in (
                "/report", "report", "/reports"
            ):

                response = analyst.generate_report()

                path = analyst.save_report(response)

                print(response)
                print(f"\nReport saved: {path}")

            else:

                print(analyst.analyze(question))

        except (KeyboardInterrupt, EOFError):

            print("\nSession interrupted.")
            break

        except (
            RuntimeError,
            FileNotFoundError,
            ValueError
        ) as error:

            print(f"ERROR: {error}")

    print("\nVigilante intelligence terminated.")


if __name__ == "__main__":
    main()