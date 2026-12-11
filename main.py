"""Entry point. Run with:  python main.py"""

from engine.game_engine import main_menu
from security.security import audit


def main():
    try:
        main_menu()
    except (KeyboardInterrupt, EOFError):
        print("\nGame closed.")
        audit("GAME_EXIT", "Reason=INTERRUPTED")


if __name__ == "__main__":
    main()