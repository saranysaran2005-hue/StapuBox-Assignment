from openai import OpenAI

from src.config import OPENAI_API_KEY
from src.database import query_historic_facts
from src.search import get_live_news_context


def compile_quiz_data(
    sport,
    difficulty
):

    # 1. Search local database

    db_query = (
        f"{sport} history "
        f"championships records rules"
    )

    db_matches = query_historic_facts(
        sport=sport,
        query_text=db_query,
        n_results=3
    )

    if db_matches:

        db_context = "\n".join(
            db_matches
        )

    else:

        db_context = (
            "No historical facts available."
        )

    # 2. Search live web

    web_context = (
        get_live_news_context(
            sport
        )
    )

    # 3. Combine contexts

    unified_context = f"""
=== HISTORICAL FACTS ===

{db_context}


=== LIVE WEB INFORMATION ===

{web_context}
"""

    # 4. Create OpenAI client

    client = OpenAI(
        api_key=OPENAI_API_KEY
    )

    system_prompt = f"""
You are an expert sports quiz generator.

Generate questions ONLY using
the context provided below.

Do not invent facts.

Context:

{unified_context}
"""

    user_prompt = f"""
Generate exactly 3 multiple-choice
questions about {sport}.

Difficulty:
{difficulty}

Use exactly this format:

Question: question text

A) option

B) option

C) option

D) option

Correct Answer: A

Explanation: explanation

---

Repeat this format for all
3 questions.
"""

    response = client.chat.completions.create(

        model="gpt-4o-mini",

        messages=[

            {
                "role": "system",
                "content": system_prompt
            },

            {
                "role": "user",
                "content": user_prompt
            }

        ],

        temperature=0.7

    )

    quiz_text = (
        response
        .choices[0]
        .message
        .content
    )

    return (
        quiz_text,
        unified_context
    )