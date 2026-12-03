const API_BASE = "http://127.0.0.1:8000/api";

async function sendRequest(url, options) {
  let response;

  try {
    response = await fetch(url, options);
  } catch (error) {
    throw new Error(
      "Cannot connect to Django. Start the backend with: python manage.py runserver"
    );
  }

  const text = await response.text();

  let data;
  try {
    data = JSON.parse(text);
  } catch (error) {
    throw new Error(
      "Cannot connect to Django. Start the backend with: python manage.py runserver"
    );
  }

  if (!response.ok) {
    throw new Error(data.error || "Request failed.");
  }

  return data;
}

export async function generateQuiz(topic, difficulty, numQuestions) {
  return sendRequest(`${API_BASE}/generate-quiz/`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      topic: topic,
      difficulty: difficulty,
      num_questions: numQuestions,
    }),
  });
}

export async function checkAnswer(quizId, questionId, selected) {
  return sendRequest(`${API_BASE}/check-answer/`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      quiz_id: quizId,
      question_id: questionId,
      selected: selected,
    }),
  });
}

export async function submitQuiz(quizId, answers) {
  return sendRequest(`${API_BASE}/submit-quiz/`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      quiz_id: quizId,
      answers: answers,
    }),
  });
}

export async function getQuizHistory() {
  return sendRequest(`${API_BASE}/quiz-history/`);
}
