import { useState } from "react";
import API from "../api/axios";

function Signup() {
  const [form, setForm] = useState({
    name: "",
    email: "",
    password: "",
  });

  const [message, setMessage] = useState("");

  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      const res = await API.post("/auth/signup", form);

      setMessage(res.data.message);

      setForm({
        name: "",
        email: "",
        password: "",
      });
    } catch (err) {
      if (err.response) {
        setMessage(err.response.data.error);
      } else {
        setMessage("Server error");
      }
    }
  };

  return (
    <div>
      <h2>Signup</h2>

      <form onSubmit={handleSubmit}>
        <input
          type="text"
          name="name"
          placeholder="Enter name"
          value={form.name}
          onChange={handleChange}
        />

        <br />
        <br />

        <input
          type="email"
          name="email"
          placeholder="Enter email"
          value={form.email}
          onChange={handleChange}
        />

        <br />
        <br />

        <input
          type="password"
          name="password"
          placeholder="Enter password"
          value={form.password}
          onChange={handleChange}
        />

        <br />
        <br />

        <button type="submit">Signup</button>
      </form>

      <br />

      {message && <p>{message}</p>}
    </div>
  );
}

export default Signup;
