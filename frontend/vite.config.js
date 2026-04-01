import { defineConfig } from "vite";

export default defineConfig({
  // Keep default root = current directory (frontend/)
  server: {
    port: 5171,
    strictPort: true,
  },
});

