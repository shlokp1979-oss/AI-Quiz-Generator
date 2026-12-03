import React, { useState } from "react";
import { checkAnswer, submitQuiz } from "../api";
import "./Quiz.css";

function Quiz({ quizData, onSubmitted }) {
  const questions = quizData.questions;
  const [currentIndex, setCurrentIndex] = useState(0);
  const [selected, setSelected] = useState("");
  const [isSubmitted, setIsSubmitted] = useState(false);
  const [feedback, setFeedback] = useState(null);
  const [answers, setAnswers] = useState({});
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const currentQuestion = questions[currentIndex];
  const isLastQuestion = currentIndex === questions.length - 1;
  const progress = ((currentIndex + 1) / questions.length) * 100;

  function selectOption(option) {
    if (isSubmitted || loading) {
      return;
    }
    setSelected(option);
    setError("");
  }

  function getOptionClass(option) {
    if (!isSubmitted || !feedback) {
      return selected === option ? "option selected" : "option";
    }

    if (option === feedback.correct_answer) {
      return "option option-correct";
    }

    if (option === selected && !feedback.is_correct) {
      return "option option-wrong";
    }

    return "option option-locked";
  }

  async function handleSubmitAnswer() {
    if (!selected) {
      setError("Please select an answer.");
      return;
    }

    setLoading(true);
    setError("");

    try {
      const data = await checkAnswer(
        quizData.quiz_id,
        currentQuestion.id,
        selected
      );
      setFeedback(data);
      setIsSubmitted(true);
      setAnswers({
        ...answers,
        [currentQuestion.id]: selected,
      });
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  async function handleNextQuestion() {
    if (isLastQuestion) {
      setLoading(true);
      setError("");

      const formattedAnswers = questions.map((question) => ({
        id: question.id,
        selected:
          question.id === currentQuestion.id
            ? selected
            : answers[question.id] || "",
      }));

      try {
        const result = await submitQuiz(quizData.quiz_id, formattedAnswers);
        onSubmitted(result);
      } catch (err) {
        setError(err.message);
        setLoading(false);
      }
      return;
    }

    setCurrentIndex(currentIndex + 1);
    setSelected("");
    setIsSubmitted(false);
    setFeedback(null);
    setError("");
  }

  return (
    <div className="card">
      <div className="quiz-meta">
        <span>
          {quizData.topic} · {quizData.difficulty}
        </span>
        <span>
          Question {currentIndex + 1} of {questions.length}
        </span>
      </div>

      <div className="progress-track">
        <div className="progress-fill" style={{ width: progress + "%" }}></div>
      </div>

      <h2>{currentQuestion.question}</h2>

      <div className="options">
        {currentQuestion.options.map((option, index) => (
          <button
            key={index}
            type="button"
            className={getOptionClass(option)}
            onClick={() => selectOption(option)}
            disabled={isSubmitted}
          >
            {option}
          </button>
        ))}
      </div>

      {feedback && (
        <div
          className={
            feedback.is_correct ? "feedback correct-box" : "feedback wrong-box"
          }
        >
          <strong>{feedback.is_correct ? "Correct" : "Incorrect"}</strong>
          {!feedback.is_correct && (
            <p>Correct answer: {feedback.correct_answer}</p>
          )}
          <p>{feedback.explanation}</p>
        </div>
      )}

      <div className="quiz-actions">
        {!isSubmitted && (
          <button
            className="primary-button"
            type="button"
            onClick={handleSubmitAnswer}
            disabled={loading}
          >
            {loading ? "Checking..." : "Submit Answer"}
          </button>
        )}

        {isSubmitted && (
          <button
            className="primary-button"
            type="button"
            onClick={handleNextQuestion}
            disabled={loading}
          >
            {loading ? "Saving result..." : "Next Question"}
          </button>
        )}
      </div>

      {error && <p className="error-text">{error}</p>}
    </div>
  );
}

export default Quiz;
