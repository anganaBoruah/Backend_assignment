import { useEffect, useState } from "react";
import api from "../api/axios";

export default function Tasks() {
  const [tasks, setTasks] = useState([]);
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [isAdmin, setIsAdmin] = useState(false);
  const [loading, setLoading] = useState(true);

  // 🔹 Fetch current user info
  const loadMe = async () => {
    const res = await api.get("/users/me");
    setIsAdmin(res.data.is_admin);
    return res.data.is_admin;
  };

  // 🔹 Load tasks based on role
  const loadTasks = async (admin) => {
    const endpoint = admin ? "/admin/tasks" : "/tasks";
    const res = await api.get(endpoint);
    setTasks(res.data);
  };

  // 🔹 Create task (USER ONLY)
  const createTask = async () => {
    if (!title.trim()) return;

    await api.post("/tasks", {
      title,
      description,
    });

    setTitle("");
    setDescription("");
    loadTasks(false);
  };

  // 🔹 Delete task (USER ONLY)
  const deleteTask = async (id) => {
    await api.delete(`/tasks/${id}`);
    loadTasks(false);
  };

  // 🔹 Init
  useEffect(() => {
    const init = async () => {
      try {
        const admin = await loadMe();
        await loadTasks(admin);
      } finally {
        setLoading(false);
      }
    };
    init();
  }, []);

  // ✅ CORRECT loading UI
  if (loading) {
    return <p>Loading tasks…</p>;
  }

  // ✅ MAIN RENDER
  return (
    <div className="container">
      <h1>Tasks</h1>

      {isAdmin && (
        <div className="admin-badge">
          Admin view: all users’ tasks
        </div>
      )}

      {/* CREATE TASK — USERS ONLY */}
      {!isAdmin && (
        <>
          <input
            placeholder="Title"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
          />

          <input
            placeholder="Description"
            value={description}
            onChange={(e) => setDescription(e.target.value)}
          />

          <button onClick={createTask}>Add Task</button>
          <hr />
        </>
      )}

      {/* TASK LIST */}
      {tasks.length === 0 ? (
        <p>No tasks found.</p>
      ) : (
        <ul className="task-list">
          {tasks.map((task) => (
            <li key={task.id} className="task-card">
              <p className="task-title">{task.title}</p>

              {task.description && (
                <p className="task-desc">{task.description}</p>
              )}

              {isAdmin && (
                <p className="task-meta">
                  Created by: <b>{task.user_email}</b>
                  <br />
                  User ID: {task.user_id}
                </p>
              )}

              {!isAdmin && (
                <button
                  className="danger"
                  onClick={() => deleteTask(task.id)}
                >
                  Delete
                </button>
              )}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
