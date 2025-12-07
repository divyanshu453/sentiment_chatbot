# tests/test_bot_flow.py
from chatbot.bot import SimpleChatbot

def test_chat_flow():
    bot = SimpleChatbot()
    bot.receive_user("I am unhappy with the service.")
    bot.receive_user("But earlier it was better.")
    final = bot.finalize()
    assert "conversation_level" in final
    assert len(final["statement_level"]) == 2
