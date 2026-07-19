from src.config import client
from src.database import search_facts
from src.search import get_live_news


def generate_quiz(sport, difficulty):

    # Historical facts
    facts = search_facts(
        sport,
        f"{sport} history records"
    )

    history = "\n".join(facts)

    # Latest news
    latest_news = get_live_news(sport)

    prompt = f"""
You are an expert Sports Quiz Generator.

Generate exactly 4 multiple-choice questions.

Sport:
{sport}

Difficulty:
{difficulty}

Historical Facts:
{history}

Latest News:
{latest_news}

Rules:

1. Use ONLY the provided information.
2. Every question must have four options.
3. Mention the correct answer.
4. Give a short explanation.

Format:

Question:
A.
B.
C.
D.
Correct Answer:
Explanation:
"""

    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=prompt
    )

    return response.text