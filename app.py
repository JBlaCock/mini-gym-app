"""Application entry point for the Mini Gym App."""

from services.storage import load_gym, save_gym
from utils.logger_config import setup_logger


def main() -> None:
    """Run the Mini Gym application."""

    logger = setup_logger()
    logger.info("Starting Mini Gym App.")

    file_path = "data/gym.json"
    manager = load_gym(file_path)

    client_count = len(manager.clients)
    trainer_count = len(manager.trainers)
    session_count = len(manager.sessions)

    if client_count == trainer_count == session_count == 0:
        print("No existing data found. Starting with an empty gym.")
        logger.warning("Started Mini Gym App with an empty manager.")
    else:
        print(
            f"Loaded {client_count} clients, "
            f"{trainer_count} trainers, "
            f"{session_count} sessions."
        )

    while True:
        print("\nMini Gym App")
        print("1. Add Client")
        print("2. Add Trainer")
        print("3. Add Session")
        print("4. Save")
        print("5. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            print("Not implemented yet.")

        elif choice == "2":
            print("Not implemented yet.")

        elif choice == "3":
            print("Not implemented yet.")

        elif choice == "4":
            save_gym(manager, file_path)
            print("Gym data saved.")
            logger.info("Gym data saved.")

        elif choice == "5":
            save_gym(manager, file_path)
            logger.info("Closing Mini Gym App.")
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
