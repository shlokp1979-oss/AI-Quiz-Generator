import React, { useState } from "react";
import Home from "./components/Home";
import Quiz from "./components/Quiz";
import Result from "./components/Result";
import History from "./components/History";
import "./App.css";

function App() {
  const [page, setPage] = useState("home");
  const [quizData, setQuizData] = useState(null);
  const [result, setResult] = useState(null);

  function goHome() {
    setPage("home");
    setQuizData(null);
    setResult(null);
  }

  function startQuiz(data) {
    setQuizData(data);
    setResult(null);
    setPage("quiz");
  }

  function showResult(data) {
    setResult(data);
    setPage("result");
  }

  return (
    <div className="app">
      <header className="top-bar">
        <button className="logo-button" onClick={goHome}>
          AI Quiz Generator
        </button>
        <nav>
          <button
            className={page === "home" ? "nav-link active" : "nav-link"}
            onClick={goHome}
          >
            Home
          </button>
          <button
            className={page === "history" ? "nav-link active" : "nav-link"}
            onClick={() => setPage("history")}
          >
            Quiz History
          </button>
        </nav>
      </header>

      <main className="page-content">
        {page === "home" && <Home onQuizGenerated={startQuiz} />}
        {page === "quiz" && quizData && (
          <Quiz quizData={quizData} onSubmitted={showResult} />
        )}
        {page === "result" && result && (
          <Result result={result} onRestart={goHome} />
        )}
        {page === "history" && <History />}
      </main>
    </div>
  );
}

export default App;
