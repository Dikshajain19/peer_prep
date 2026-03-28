import { useParams } from "react-router-dom";
import { useEffect, useState } from "react";
import axios from "axios";

export default function Questions() {
  const { topicName } = useParams();
  const [questions, setQuestions] = useState([]);
  const [selectedAnswers, setSelectedAnswers] = useState({});

  useEffect(() => {
    axios
      .get(`http://127.0.0.1:8000/api/questions/?topic=${topicName}`)
      .then((res) => setQuestions(res.data))
      .catch((err) => console.error(err));
  }, [topicName]);

  const handleSelect = (qId, option) => {
    setSelectedAnswers({
      ...selectedAnswers,
      [qId]: option,
    });
  };

  return (
    <div className="min-h-screen bg-emerald-50 p-8">
      
      <h2 className="text-3xl font-bold text-gray-800 mb-8 text-center">
        {topicName} Questions ❓
      </h2>

      <div className="space-y-8 max-w-3xl mx-auto">
        
        {questions.map((q, index) => (
          <div
            key={q.id}
            className="bg-white p-6 rounded-2xl shadow-md"
          >
            <h3 className="font-semibold text-lg mb-4">
              {index + 1}. {q.title}
            </h3>

            <div className="grid gap-3">
              
              {["A", "B", "C", "D"].map((opt) => {
                const value = q[`option_${opt.toLowerCase()}`];

                return (
                  <button
                    key={opt}
                    onClick={() => handleSelect(q.id, opt)}
                    className={`p-3 rounded-lg border text-left transition 
                      ${
                        selectedAnswers[q.id] === opt
                          ? "bg-emerald-600 text-white"
                          : "bg-gray-100 hover:bg-emerald-100"
                      }`}
                  >
                    {opt}. {value}
                  </button>
                );
              })}

            </div>
          </div>
        ))}

      </div>
    </div>
  );
}