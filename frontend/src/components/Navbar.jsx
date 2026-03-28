import { Link } from "react-router-dom";

export default function Navbar() {
  return (
    <nav className="bg-emerald-600 text-white px-8 py-4 shadow-md flex justify-between items-center">
      
      <h1 className="text-xl font-bold tracking-wide">
        PeerPrep ⚔️
      </h1>

      <div className="flex gap-6 text-sm font-medium">
        <Link to="/" className="hover:text-amber-300">Practice</Link>
        <Link to="/combat" className="hover:text-amber-300">Combat</Link>
        <Link to="/performance" className="hover:text-amber-300">Performance</Link>
        <Link to="/login" className="hover:text-amber-300">Login</Link>
      </div>

    </nav>
  );
}