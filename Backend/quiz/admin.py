from django.contrib import admin

from .models import GeneratedQuiz, QuizHistory


@admin.register(GeneratedQuiz)
class GeneratedQuizAdmin(admin.ModelAdmin):
    list_display = ("id", "topic", "difficulty", "total_questions", "created_at")


@admin.register(QuizHistory)
class QuizHistoryAdmin(admin.ModelAdmin):
    list_display = ("id", "topic", "score", "total_questions", "created_at")
