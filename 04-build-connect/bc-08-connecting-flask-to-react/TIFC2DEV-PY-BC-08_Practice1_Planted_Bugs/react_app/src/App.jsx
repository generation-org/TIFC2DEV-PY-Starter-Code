import { useEffect, useState } from "react";
import axios from "axios";

function App() {
  const [posts, setPosts] = useState([]);

  useEffect(() => {
    const apiUrl = import.meta.env.VITE_API_URL;

    axios
      .get(`${apiUrl}/posts`)
      .then((response) => {
        setPosts(response.data.posts);
      })
      .catch((error) => {
        console.error("Request failed:", error);
      });
  }, []);

  return (
    <main>
      <h1>Posts</h1>

      {posts.map((post) => (
        <p key={post.id}>
          <strong>{post.author}</strong>: {post.content}
        </p>
      ))}
    </main>
  );
}

export default App;