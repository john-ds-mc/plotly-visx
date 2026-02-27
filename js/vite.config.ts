import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import anywidget from "@anywidget/vite";

export default defineConfig({
  plugins: [anywidget(), react()],
  define: {
    // Replace Node.js globals with browser-safe values
    'process.env.NODE_ENV': JSON.stringify('production'),
    'process.env': JSON.stringify({}),
  },
  build: {
    outDir: "../src/plotly_visx/static",
    lib: {
      entry: "src/index.tsx",
      formats: ["es"],
      fileName: () => "index.js",
    },
    // Don't externalize anything - bundle everything for anywidget
    rollupOptions: {
      output: {
        // Ensure all chunks are inlined
        inlineDynamicImports: true,
      },
    },
  },
});
