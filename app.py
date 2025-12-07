# app.py
import sys
from chatbot.bot import SimpleChatbot
import json

def main():
    bot = SimpleChatbot("SentimentBuddy")
    print("SentimentBuddy — a simple chatbot with sentiment analysis")
    print("Type messages. When finished, type 'done' or 'exit' to end and see sentiment summary.\n")

    while True:
        try:
            user = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nExiting.")
            break

        if not user:
            continue

        reply = bot.receive_user(user)
        print(f"{bot.persona}: {reply}")

        if user.lower() in {"done", "exit", "quit", "bye"}:
            break

    final = bot.finalize()

    # Pretty print summary
    print("\n--- Statement-level sentiment ---")
    for i, s in enumerate(final["statement_level"], 1):
        label = s["label"]
        comp = s["scores"]["compound"]
        print(f"{i}. \"{s['text']}\"  -> {label} (compound={comp:.3f})")

    conv = final["conversation_level"]
    print("\n--- Conversation-level sentiment ---")
    print(f"Overall conversation sentiment: {conv['overall_label']} (mean_compound = {conv['mean_compound']:.3f})")
    print("Label counts:", conv["details"]["label_counts"])

    print("\n--- Trend summary ---")
    print(final["trend_summary"])

    # Optionally save to JSON file
    try:
        with open("session_summary.json", "w", encoding="utf-8") as f:
            json.dump(final, f, indent=2)
        print("\nSaved session_summary.json")
    except Exception:
        pass

if __name__ == "__main__":
    main()
