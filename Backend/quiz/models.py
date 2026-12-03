from django.db import models


class GeneratedQuiz(models.Model):
    """Stores a generated quiz so answers stay on the backend."""

    topic = models.CharField(max_length=100)
    difficulty = models.CharField(max_length=20)
    total_questions = models.IntegerField()
    questions_json = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.topic} ({self.difficulty})"


class QuizHistory(models.Model):
    """Saves each quiz result shown on the History page."""

    topic = models.CharField(max_length=100)
    difficulty = models.CharField(max_length=20)
    total_questions = models.IntegerField()
    correct_answers = models.IntegerField()
    wrong_answers = models.IntegerField()
    score = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.topic} - {self.score}/{self.total_questions}"
