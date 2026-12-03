from rest_framework import serializers

from .models import QuizHistory


class QuizHistorySerializer(serializers.ModelSerializer):
    date = serializers.DateTimeField(source="created_at", format="%d %b %Y, %I:%M %p")

    class Meta:
        model = QuizHistory
        fields = [
            "id",
            "topic",
            "difficulty",
            "total_questions",
            "correct_answers",
            "wrong_answers",
            "score",
            "date",
        ]
