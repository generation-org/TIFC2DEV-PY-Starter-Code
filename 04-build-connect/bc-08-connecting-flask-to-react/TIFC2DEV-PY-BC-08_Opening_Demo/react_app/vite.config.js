import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  // Development proxy: an alternative to Flask-CORS. Shown, not used in practice.
  // React would call /api/posts; Vite forwards it to http://localhost:5000/posts.
  // Keep the rewrite line: Flask routes have no /api prefix, so without it Flask sends 404.
  // server: {
  //   proxy: {
  //     '/api': {
  //       target: 'http://localhost:5000',
  //       changeOrigin: true,
  //       rewrite: (path) => path.replace(/^\/api/, ''),
  //     },
  //   },
  // },
})
