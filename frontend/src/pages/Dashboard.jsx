import { Link, useNavigate } from "react-router-dom";

export default function Dashboard() {
  const navigate = useNavigate();

  const logout = () => {
    localStorage.removeItem("token");
    navigate("/login");
  };

  return (
    <div className="container">
      <h1>Dashboard</h1>
      <p className="subtitle">Welcome back 👋</p>

      <div style={{ marginBottom: "20px" }}>
        <Link to="/tasks">
          <button>Go to Tasks</button>
        </Link>
      </div>

      <button className="danger" onClick={logout}>
        Logout
      </button>
    </div>
  );
}
