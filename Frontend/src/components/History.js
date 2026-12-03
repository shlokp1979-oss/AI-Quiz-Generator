import React, { useEffect, useState } from "react";
import { getQuizHistory } from "../api";
import "./History.css";

function History() {
  const [history, setHistory] = useState([]);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadHistory() {
      try {
        const data = await getQuizHistory();
        setHistory(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    loadHistory();
  }, []);

  return (
    <div className="card">
      <h2>Quiz History</h2>
      <p className="subtitle">Your previous quiz results saved in MySQL.</p>

      {loading && <p>Loading history...</p>}
      {error && <p className="error-text">{error}</p>}

      {!loading && !error && history.length === 0 && (
        <p>No quiz history yet. Generate a quiz to get started.</p>
      )}

      <div className="history-list">
        {history.map((item) => (
          <div className="history-item" key={item.id}>
            <div>
              <h3>{item.topic}</h3>
              <p>{item.date}</p>
            </div>
            <div className="history-score">
              Score: {item.score}/{item.total_questions}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default History;
