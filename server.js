import express from "express";
import { fileURLToPath } from "url";
import path from "path";
import { generateImage } from "./src/generate.js";

const __dirname = path.dirname(fileURLToPath(import.meta.url));

const app = express();
const PORT = process.env.PORT || 3000;
const HOST = process.env.HOST || "0.0.0.0";

app.use(express.static(path.join(__dirname, "public")));

app.get("/healthz", (_req, res) => {
  res.json({ status: "ok" });
});

app.get("/api/generate", (req, res) => {
  const prompt = String(req.query.prompt || "").slice(0, 200);
  const size = Math.min(Math.max(parseInt(req.query.size, 10) || 512, 64), 1024);

  try {
    const buffer = generateImage(prompt, { width: size, height: size });
    res.setHeader("Content-Type", "image/png");
    res.setHeader("Cache-Control", "no-store");
    res.send(buffer);
  } catch (err) {
    console.error("Image generation failed:", err);
    res.status(500).json({ error: "generation_failed" });
  }
});

app.listen(PORT, HOST, () => {
  console.log(`cursor-image-gen listening on http://${HOST}:${PORT}`);
});
