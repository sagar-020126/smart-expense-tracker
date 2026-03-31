import { useState } from "react";
import API from "../api/axios";

function Login() {

  const [form, setForm] = useState({
    email: "",
    password: ""
  });

  const [message, setMessage] = useState("");

  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    try {

      const res = await API.post("/auth/login", form);

      const token = res.data.access_token;

      localStorage.setItem("token", token);

      setMessage("Login successful");

      console.log(token);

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

      <h2>Login</h2>

      <form onSubmit={handleSubmit}>

        <input
          type="email"
          name="email"
          placeholder="Enter email"
          value={form.email}
          onChange={handleChange}
        />

        <br /><br />

        <input
          type="password"
          name="password"
          placeholder="Enter password"
          value={form.password}
          onChange={handleChange}
        />

        <br /><br />

        <button type="submit">
          Login
        </button>

      </form>

      <br />

      {message && <p>{message}</p>}

    </div>
  );
}

export default Login;