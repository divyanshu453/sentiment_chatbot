# Chatbot with Sentiment Analysis

## Overview
This project implements a simple chatbot that collects the full conversation and performs sentiment analysis.

- **Tier 1 (Required)**: Conversation-level sentiment (aggregate).
- **Tier 2 (Implemented)**: Statement-level sentiment for every user message + trend summary.

## Technologies
- Python 3.8+
- NLTK VADER sentiment analyzer
- pytest (for tests)

## How to run (local)
1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # or venv\Scripts\activate on Windows
