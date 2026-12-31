"""Run PurposeForgeAI in a terminal."""

from purpose_forge import PurposeForgeAI


def main() -> None:
    assistant = PurposeForgeAI()
    print("PurposeForgeAI 0.2.0 — 2026 machine-learning prototype")
    print("Type /help for help or /quit to exit.")
    while True:
        try:
            user_text = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nPurposeForgeAI: Goodbye.")
            break

        if user_text.lower() in {"/quit", "/exit"}:
            print("PurposeForgeAI: Goodbye.")
            break
        print("PurposeForgeAI:", assistant.reply(user_text))


if __name__ == "__main__":
    main()
