from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .gemini_service import generate_questions
from .models import GeneratedQuiz, QuizHistory
from .serializers import QuizHistorySerializer


def get_selected_answers(answers):
    """Turn the answer list into a dictionary. Each question is counted once."""

    selected_map = {}
    for answer in answers:
        try:
            question_index = int(answer.get("id"))
        except (TypeError, ValueError, AttributeError):
            continue
        selected_map[question_index] = answer.get("selected", "")
    return selected_map


def score_quiz(questions, answers):
    """Score using stored correct answers. Count each question only once."""

    selected_map = get_selected_answers(answers)
    total = len(questions)
    correct_count = 0
    wrong_count = 0
    unanswered_count = 0
    review = []

    for index, item in enumerate(questions):
        selected = selected_map.get(index, "")
        if selected is None:
            selected = ""
        selected = str(selected).strip()
        correct = item.get("correct_answer", "")
        explanation = item.get("explanation", "The correct answer is " + str(correct) + ".")

        if selected == "":
            unanswered_count += 1
            is_correct = False
        elif selected == correct:
            correct_count += 1
            is_correct = True
        else:
            wrong_count += 1
            is_correct = False

        review.append(
            {
                "id": index,
                "question": item.get("question", ""),
                "options": item.get("options", []),
                "selected": selected,
                "correct_answer": correct,
                "explanation": explanation,
                "is_correct": is_correct,
                "is_unanswered": selected == "",
            }
        )

    percentage = 0
    if total > 0:
        percentage = round((correct_count / total) * 100)

    return {
        "total_questions": total,
        "correct_answers": correct_count,
        "wrong_answers": wrong_count,
        "unanswered_questions": unanswered_count,
        "score": correct_count,
        "percentage": percentage,
        "review": review,
    }


@api_view(["POST"])
def generate_quiz(request):
    """Create quiz questions with Gemini and return them without answers."""

    topic = str(request.data.get("topic", "")).strip()
    difficulty = str(request.data.get("difficulty", "Easy")).strip()
    num_questions = request.data.get("num_questions", 5)

    if not topic:
        return Response(
            {"error": "Please enter a topic."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    try:
        num_questions = int(num_questions)
    except (TypeError, ValueError):
        return Response(
            {"error": "Number of questions must be a number."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    if num_questions not in [5, 10, 15]:
        return Response(
            {"error": "Choose 5, 10 or 15 questions."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    if difficulty not in ["Easy", "Medium", "Hard"]:
        return Response(
            {"error": "Choose Easy, Medium or Hard."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    try:
        questions = generate_questions(topic, difficulty, num_questions)
    except Exception as error:
        return Response(
            {"error": str(error)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

    quiz = GeneratedQuiz.objects.create(
        topic=topic,
        difficulty=difficulty,
        total_questions=len(questions),
        questions_json=questions,
    )

    # Do not send correct answers or explanations to the frontend yet
    public_questions = []
    for index, item in enumerate(questions):
        public_questions.append(
            {
                "id": index,
                "question": item["question"],
                "options": item["options"],
            }
        )

    return Response(
        {
            "quiz_id": quiz.id,
            "topic": quiz.topic,
            "difficulty": quiz.difficulty,
            "questions": public_questions,
        }
    )


@api_view(["POST"])
def check_answer(request):
    """Check one answer using the stored quiz data. Do not call Gemini again."""

    quiz_id = request.data.get("quiz_id")
    question_id = request.data.get("question_id")
    selected = str(request.data.get("selected", "")).strip()

    if not selected:
        return Response(
            {"error": "Please select an answer."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    try:
        quiz = GeneratedQuiz.objects.get(id=quiz_id)
    except GeneratedQuiz.DoesNotExist:
        return Response(
            {"error": "Quiz not found. Please generate a new quiz."},
            status=status.HTTP_404_NOT_FOUND,
        )

    try:
        question_index = int(question_id)
    except (TypeError, ValueError):
        return Response(
            {"error": "Invalid question."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    questions = quiz.questions_json
    if question_index < 0 or question_index >= len(questions):
        return Response(
            {"error": "Question not found."},
            status=status.HTTP_404_NOT_FOUND,
        )

    item = questions[question_index]
    correct = item.get("correct_answer", "")
    explanation = item.get("explanation", "The correct answer is " + str(correct) + ".")
    is_correct = selected == correct

    return Response(
        {
            "question_id": question_index,
            "selected": selected,
            "is_correct": is_correct,
            "correct_answer": correct,
            "explanation": explanation,
        }
    )


@api_view(["POST"])
def submit_quiz(request):
    """Check all answers, save the result in MySQL, and return the score."""

    quiz_id = request.data.get("quiz_id")
    answers = request.data.get("answers", [])

    try:
        quiz = GeneratedQuiz.objects.get(id=quiz_id)
    except GeneratedQuiz.DoesNotExist:
        return Response(
            {"error": "Quiz not found. Please generate a new quiz."},
            status=status.HTTP_404_NOT_FOUND,
        )

    scored = score_quiz(quiz.questions_json, answers)

    history = QuizHistory.objects.create(
        topic=quiz.topic,
        difficulty=quiz.difficulty,
        total_questions=scored["total_questions"],
        correct_answers=scored["correct_answers"],
        wrong_answers=scored["wrong_answers"],
        score=scored["score"],
    )

    return Response(
        {
            "total_questions": scored["total_questions"],
            "correct_answers": scored["correct_answers"],
            "wrong_answers": scored["wrong_answers"],
            "unanswered_questions": scored["unanswered_questions"],
            "score": scored["score"],
            "percentage": scored["percentage"],
            "review": scored["review"],
            "topic": history.topic,
            "difficulty": history.difficulty,
        }
    )


@api_view(["GET"])
def quiz_history(request):
    """Return previous quiz results from MySQL."""

    history = QuizHistory.objects.all()
    serializer = QuizHistorySerializer(history, many=True)
    return Response(serializer.data)
