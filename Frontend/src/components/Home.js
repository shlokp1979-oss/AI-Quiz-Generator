import React, { useState } from "react";
import { generateQuiz } from "../api";
import "./Home.css";

function Home({ onQuizGenerated }) {
  const [topic, setTopic] = useState("");
  const [difficulty, setDifficulty] = useState("Easy");
  const [numQuestions, setNumQuestions] = useState(5);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleSubmit(event) {
    event.preventDefault();
    setError("");

    if (!topic.trim()) {
      setError("Please enter a topic.");
      return;
    }

    setLoading(true);

    try {
      const data = await generateQuiz(topic, difficulty, numQuestions);
      onQuizGenerated(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="card">
      <h1>AI Quiz Generator</h1>
      <p className="subtitle">
        Enter a topic and let AI create a multiple choice quiz for you.
      </p>

      <form onSubmit={handleSubmit} className="quiz-form">
        <label>
          Topic
          <input
            type="text"
            placeholder="Python, HTML, JavaScript..."
            value={topic}
            onChange={(event) => setTopic(event.target.value)}
          />
        </label>

        <label>
          Difficulty
          <select
            value={difficulty}
            onChange={(event) => setDifficulty(event.target.value)}
          >
            <option value="Easy">Easy</option>
            <option value="Medium">Medium</option>
            <option value="Hard">Hard</option>
          </select>
        </label>

        <label>
          Number of questions
          <select
            value={numQuestions}
            onChange={(event) => setNumQuestions(Number(event.target.value))}
          >
            <option value={5}>5</option>
            <option value={10}>10</option>
            <option value={15}>15</option>
          </select>
        </label>

        <button className="primary-button" type="submit" disabled={loading}>
          {loading ? "Generating Quiz..." : "Generate Quiz"}
        </button>
      </form>

      {error && <p className="error-text">{error}</p>}
    </div>
  );
}

export default Home;
