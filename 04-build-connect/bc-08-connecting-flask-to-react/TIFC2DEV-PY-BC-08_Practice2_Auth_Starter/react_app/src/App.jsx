import { useEffect, useState } from "react";
import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL,
});

// TASK 2: add a request interceptor to `api` here.
// It should read the token from localStorage and, only if a token exists,
// set the Authorization header to `Bearer <token>`.

function App() {
  const [posts, setPosts] = useState([]);
  const [message, setMessage] = useState("");

  useEffect(() => {
    api
      .get("/posts")
      .then((response) => setPosts(response.data.posts))
      .catch(() => setMessage("Could not load posts."));
  }, []);

  const login = async () => {
    try {
      const response = await api.post("/login", {
        username: "amara",
        password: "password123",
      });
      console.log("Login response:", response.data);
      // TASK 1: store the token from the response in localStorage
      // under the key "access_token".
      setMessage("Logged in.");
    } catch (error) {
      setMessage(`Login failed: ${error.response?.status ?? "no response"}`);
    }
  };

  const createPost = async () => {
    try {
      const response = await api.post("/posts", { content: "Posted from React" });
      setMessage(`Created post ${response.data.id} (status ${response.status})`);
      setPosts((current) => [...current, response.data]);
    } catch (error) {
      setMessage(`Request failed: ${error.response?.status ?? "no response"}`);
    }
  };

  const clearToken = () => {
    localStorage.removeItem("access_token");
    setMessage("Token removed from localStorage.");
  };

  return (
    <main>
      <h1>Posts</h1>
      <button onClick={login}>Log in</button>
      <button onClick={createPost}>Create Post</button>
      <button onClick={clearToken}>Clear Token</button>
      {message && <p>{message}</p>}
      {posts.map((post) => (
        <p key={post.id}>
          <strong>{post.author}</strong>: {post.content}
        </p>
      ))}
    </main>
  );
}

export default App;
