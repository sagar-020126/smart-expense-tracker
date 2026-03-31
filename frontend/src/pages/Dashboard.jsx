import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import API from "../api/axios";

function Dashboard() {
  const navigate = useNavigate();
  const [expenses, setExpenses] = useState([]);

  const [form, setForm] = useState({
    category: "",
    amount: "",
    description: "",
    date: "",
  });
  const [editId, setEditId] = useState(null);
  const [message, setMessage] = useState("");

  const handleLogout = () => {
    localStorage.removeItem("token");

    navigate("/login");
  };
  // Fetch Expenses
  const fetchExpenses = async () => {
    try {
      const res = await API.get("/expenses/");
      setExpenses(res.data);
    } catch (err) {
      console.log("Error fetching expenses");
    }
  };

  const deleteExpense = async (id) => {
    try {
      await API.delete(`/expenses/${id}`);
      fetchExpenses();
    } catch (err) {
      console.log("Error deleting expense");
    }
  };

  const handleEdit = (expense) => {
    setForm({
      category: expense.category,
      amount: expense.amount,
      description: expense.description,
      date: expense.date,
    });

    setEditId(expense.id);
  };

  useEffect(() => {
    fetchExpenses();
  }, []);

  // Handle Input
  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });
  };

  // Add Expense
  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      if (editId) {
        await API.put(`/expenses/${editId}`, form);
        setMessage("Expense updated successfully");
      } else {
        await API.post("/expenses/", form);
        setMessage("Expense added successfully");
      }

      setForm({
        category: "",
        amount: "",
        description: "",
        date: "",
      });

      setEditId(null);

      fetchExpenses();
    } catch (err) {
      setMessage("Error saving expense");
    }
  };

  return (
    <div>
      <h2>Dashboard</h2>

      <button onClick={handleLogout}>Logout</button>

      <h3>Add Expense</h3>

      <form onSubmit={handleSubmit}>
        <input
          type="text"
          name="category"
          placeholder="Category"
          value={form.category}
          onChange={handleChange}
        />

        <br />
        <br />

        <input
          type="number"
          name="amount"
          placeholder="Amount"
          value={form.amount}
          onChange={handleChange}
        />

        <br />
        <br />

        <input
          type="text"
          name="description"
          placeholder="Description"
          value={form.description}
          onChange={handleChange}
        />

        <br />
        <br />

        <input
          type="date"
          name="date"
          value={form.date}
          onChange={handleChange}
        />

        <br />
        <br />

        <button type="submit">
          {editId ? "Update Expense" : "Add Expense"}
        </button>
      </form>

      <br />

      {message && <p>{message}</p>}

      <hr />

      <h3>All Expenses</h3>

      {expenses.length === 0 ? (
        <p>No expenses found</p>
      ) : (
        expenses.map((exp) => (
          <div key={exp.id}>
            <p>
              <b>{exp.category}</b>
            </p>
            <p>Amount: {exp.amount}</p>
            <p>{exp.description}</p>
            <p>{exp.date}</p>

            <button onClick={() => handleEdit(exp)}>Edit</button>

            <button onClick={() => deleteExpense(exp.id)}>Delete</button>
            <hr />
          </div>
        ))
      )}
    </div>
  );
}

export default Dashboard;
