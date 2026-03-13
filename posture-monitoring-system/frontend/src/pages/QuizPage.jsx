import React, { useState, useEffect } from 'react';

function QuizPage() {
  const [questions, setQuestions] = useState([]);
  const [currentQuestionIndex, setCurrentQuestionIndex] = useState(0);
  const [score, setScore] = useState(0);

  useEffect(() => {
    const fetchQuestions = async () => {
      try {
        const response = await fetch('/api/quiz/questions');
        const data = await response.json();
        setQuestions(data);
      } catch (error) {
        console.error('Error fetching quiz questions:', error);
      }
    };

    fetchQuestions();
  }, []);

  const handleAnswer = (isCorrect) => {
    if (isCorrect) {
      setScore(score + 1);
    }
    if (currentQuestionIndex < questions.length - 1) {
      setCurrentQuestionIndex(currentQuestionIndex + 1);
    }
  };

  if (!questions.length) return <div>Loading quiz...</div>;

  const currentQuestion = questions[currentQuestionIndex];

  return (
    <div className="quiz-page">
      <h1>Posture Quiz</h1>
      <div className="quiz-container">
        <h2>{currentQuestion.question}</h2>
        {currentQuestion.options.map((option, idx) => (
          <button key={idx} onClick={() => handleAnswer(option.isCorrect)}>
            {option.text}
          </button>
        ))}
        <p>Score: {score}/{questions.length}</p>
      </div>
    </div>
  );
}

export default QuizPage;
