import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import axios from "axios";


export default function Practice() {
  const [topics, setTopics] = useState([]);
  const navigate = useNavigate();

  useEffect(() => {
    axios
      .get("http://127.0.0.1:8000/api/questions/topics/")
      .then((res) => setTopics(res.data))
      .catch((err) => console.error(err));
  }, []);

  return (
    <div className="min-h-screen bg-emerald-50 p-8">
      
      <h2 className="text-3xl font-bold text-gray-800 mb-8 text-center">
        Choose a Topic 📚
      </h2>

      <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-8">
        
        {topics.map((topic) => (
          <div
            key={topic.id}
            onClick={() => navigate(`/practice/${topic.name}`)}
            className="bg-white p-6 rounded-2xl shadow-md hover:shadow-xl hover:scale-105 transition duration-300 cursor-pointer border-l-4 border-emerald-500"
          >
            <h3 className="text-xl font-semibold text-gray-700 text-center">
              {topic.name}
            </h3>
          </div>
        ))}

      </div>
    </div>
  );
}