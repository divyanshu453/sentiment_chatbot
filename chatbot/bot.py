# chatbot/bot.py
from typing import List
from .sentiment import SentimentAnalyzer

class SimpleChatbot:
    """
    A minimal chatbot that:
      - Collects full conversation history (only user messages used for sentiment)
      - Replies with canned / echo responses
      - At end-of-session, produces statement-level and conversation-level sentiment.
    """

    def __init__(self, persona_name: str = "AssistBot"):
        self.persona = persona_name
        self.user_messages: List[str] = []
        self.history: List[dict] = []
        self.sentiment = SentimentAnalyzer()

    def receive_user(self, text: str) -> str:
        """
        Accepts user text, stores it, and returns a bot reply.
        The reply logic is intentionally simple for the assignment:
          - if user says bye/exit/done -> returns termination acknowledgement
          - otherwise, echo + supportive phrase
        """
        self.user_messages.append(text)
        self.history.append({"from": "user", "text": text})
        lower = text.strip().lower()
        if lower in {"bye", "exit", "quit", "done"}:
            reply = "Thanks — I'll summarize the conversation sentiment now."
        elif "?" in text:
            reply = "Good question. I'll think about that — meanwhile, could you tell me more?"
        elif any(w in lower for w in ["not", "disappoint", "angry", "hate", "sad"]):
            reply = "I'm sorry to hear that. Can you share more details so I can help?"
        else:
            reply = "Thanks for sharing. Tell me more or say 'done' when finished."

        self.history.append({"from": "bot", "text": reply})
        return reply

    def finalize(self) -> dict:
        """
        Produce final outputs:
          - per-statement sentiments (Tier 2)
          - conversation-level sentiment (Tier 1)
          - trend summary
        """
        statement_level = self.sentiment.analyze_statements(self.user_messages)
        conversation_level = self.sentiment.conversation_sentiment(self.user_messages)
        trend = self.sentiment.summarize_trend(self.user_messages)

        result = {
            "statement_level": statement_level,
            "conversation_level": conversation_level,
            "trend_summary": trend,
            "history": self.history
        }
        return result
