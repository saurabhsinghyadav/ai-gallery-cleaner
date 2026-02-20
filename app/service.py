import sys

from app.ui import create_app


def main():

    try:
        print("Starting AI Gallery Cleaner...")
        print("Loading UI components...")
        app = create_app()
        print("✓ Application window opened. Close the window or press Ctrl+C to exit.")
        app.run()
    except KeyboardInterrupt:
        print("\nApplication closed by user.")
        sys.exit(0)
    except Exception as e:
        print(f"Error starting application: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
