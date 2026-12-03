import os
import sys

import django

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "quiz_project.settings")
django.setup()

from quiz.views import score_quiz


questions = [
    {
        "question": "What is 2 + 2?",
        "options": ["3", "4", "5", "6"],
        "correct_answer": "4",
        "explanation": "2 + 2 equals 4.",
    },
    {
        "question": "What color is the sky on a clear day?",
        "options": ["Red", "Blue", "Green", "Yellow"],
        "correct_answer": "Blue",
        "explanation": "The sky looks blue.",
    },
    {
        "question": "HTML stands for?",
        "options": [
            "Hyper Text Markup Language",
            "Home Tool Markup Language",
            "Hyperlinks Text Mark Language",
            "High Text Markup Language",
        ],
        "correct_answer": "Hyper Text Markup Language",
        "explanation": "HTML is Hyper Text Markup Language.",
    },
]

answers = [
    {"id": 0, "selected": "4"},
    {"id": 1, "selected": "Red"},
    {"id": 2, "selected": ""},
    {"id": 0, "selected": "4"},
]

result = score_quiz(questions, answers)

assert result["total_questions"] == 3
assert result["correct_answers"] == 1
assert result["wrong_answers"] == 1
assert result["unanswered_questions"] == 1
assert result["score"] == 1
assert result["percentage"] == 33
assert result["review"][0]["is_correct"] is True
assert result["review"][1]["is_correct"] is False
assert result["review"][2]["is_unanswered"] is True

print("Scoring tests passed.")
