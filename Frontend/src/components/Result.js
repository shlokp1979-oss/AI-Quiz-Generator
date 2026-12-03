import React from "react";
import "./Result.css";

function Result({ result, onRestart }) {
  const review = result.review || [];

  return (
    <div className="card result-card">
      <h2>Quiz Result</h2>
      <p className="subtitle">
        {result.topic} · {result.difficulty}
      </p>

      <div className="score-circle">
        <strong>
          {result.score}/{result.total_questions}
        </strong>
        <span>{result.percentage}% Score</span>
      </div>

      <div className="result-grid">
        <div className="result-box">
          <span>Total Questions</span>
          <strong>{result.total_questions}</strong>
        </div>
        <div className="result-box correct">
          <span>Correct Answers</span>
          <strong>{result.correct_answers}</strong>
        </div>
        <div className="result-box wrong">
          <span>Wrong Answers</span>
          <strong>{result.wrong_answers}</strong>
        </div>
        <div className="result-box unanswered">
          <span>Unanswered</span>
          <strong>{result.unanswered_questions || 0}</strong>
        </div>
        <div className="result-box">
          <span>Final Score</span>
          <strong>{result.score}</strong>
        </div>
        <div className="result-box">
          <span>Percentage</span>
          <strong>{result.percentage}%</strong>
        </div>
      </div>

      <h3 className="review-title">Question Review</h3>
      <div className="review-list">
        {review.map((item, index) => (
          <div className="review-item" key={item.id}>
            <p className="review-question">
              {index + 1}. {item.question}
            </p>
            <p>
              Your answer:{" "}
              {item.is_unanswered ? "Not answered" : item.selected}
            </p>
            <p>Correct answer: {item.correct_answer}</p>
            <p className="review-explanation">{item.explanation}</p>
            <span
              className={
                item.is_unanswered
                  ? "review-tag unanswered-tag"
                  : item.is_correct
                  ? "review-tag correct-tag"
                  : "review-tag wrong-tag"
              }
            >
              {item.is_unanswered
                ? "Unanswered"
                : item.is_correct
                ? "Correct"
                : "Incorrect"}
            </span>
          </div>
        ))}
      </div>

      <button className="primary-button" type="button" onClick={onRestart}>
        Generate New Quiz
      </button>
    </div>
  );
}

export default Result;
