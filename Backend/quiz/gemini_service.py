import json
import re

import requests
from django.conf import settings


def generate_questions(topic, difficulty, num_questions):
    """Ask Gemini to create multiple choice questions and return them as a list."""

    api_key = settings.GEMINI_API_KEY
    if not api_key or api_key == "your_gemini_api_key_here":
        raise ValueError("Please add your Gemini API key in Backend/.env")

    prompt = f"""
Create {num_questions} multiple choice quiz questions about {topic}.
Difficulty level: {difficulty}.

Rules:
- Each question must have exactly 4 options.
- Only one option is correct.
- Keep questions clear and beginner friendly.
- Add a short simple explanation for the correct answer.
- Return ONLY valid JSON. No extra text.

JSON format:
{{
  "questions": [
    {{
      "question": "Question text",
      "options": ["option 1", "option 2", "option 3", "option 4"],
      "correct_answer": "option 1",
      "explanation": "A short reason why this answer is correct."
    }}
  ]
}}
"""

    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"{settings.GEMINI_MODEL}:generateContent"
    )

    payload = {
        "contents": [
            {
                "parts": [{"text": prompt}],
            }
        ],
        "generationConfig": {
            "temperature": 0.7,
            "responseMimeType": "application/json",
        },
    }

    response = requests.post(
        url,
        params={"key": api_key},
        json=payload,
        timeout=60,
    )

    if response.status_code != 200:
        raise ValueError("Gemini API error: " + response.text)

    data = response.json()

    try:
        text = data["candidates"][0]["content"]["parts"][0]["text"]
    except (KeyError, IndexError):
        raise ValueError("Gemini did not return any questions.")

    questions = parse_questions(text, num_questions)
    return questions


def parse_questions(text, num_questions):
    """Turn Gemini text into a Python list of questions."""

    cleaned = text.strip()
    cleaned = re.sub(r"^```json", "", cleaned)
    cleaned = re.sub(r"^```", "", cleaned)
    cleaned = re.sub(r"```$", "", cleaned)
    cleaned = cleaned.strip()

    parsed = json.loads(cleaned)
    questions = parsed.get("questions", [])

    clean_list = []
    for item in questions:
        options = item.get("options", [])
        correct = item.get("correct_answer", "")
        question_text = item.get("question", "").strip()

        if not question_text or len(options) != 4:
            continue

        if correct not in options:
            correct = options[0]

        explanation = str(item.get("explanation", "")).strip()
        if not explanation:
            explanation = "The correct answer is " + correct + "."

        clean_list.append(
            {
                "question": question_text,
                "options": options,
                "correct_answer": correct,
                "explanation": explanation,
            }
        )

    if not clean_list:
        raise ValueError("Could not read questions from Gemini.")

    return clean_list[:num_questions]
