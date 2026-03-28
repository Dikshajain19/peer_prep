import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Navbar from "./components/Navbar";
import Practice from "./pages/Practice";
import Questions from "./pages/Questions";
function App() {
  return (
    <Router>
      <Navbar />
      <Routes>
        <Route path="/" element={<Practice />} />
        <Route path="/practice/:topicName" element={<Questions />} />
      </Routes>
    </Router>
  );
}

export default App;