from django.urls import path

from .views import check_answer, generate_quiz, quiz_history, submit_quiz

urlpatterns = [
    path("generate-quiz/", generate_quiz, name="generate-quiz"),
    path("check-answer/", check_answer, name="check-answer"),
    path("submit-quiz/", submit_quiz, name="submit-quiz"),
    path("quiz-history/", quiz_history, name="quiz-history"),
]
