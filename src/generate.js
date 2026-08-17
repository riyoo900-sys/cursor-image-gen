import { PNG } from "pngjs";

// Deterministic string hash (FNV-1a 32-bit) so identical prompts yield identical images.
export function hashSeed(text) {
  let h = 0x811c9dc5;
  for (let i = 0; i < text.length; i++) {
    h ^= text.charCodeAt(i);
    h = Math.imul(h, 0x01000193);
  }
  return h >>> 0;
}

// Small, fast, seedable PRNG.
function mulberry32(seed) {
  let a = seed >>> 0;
  return function () {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function hslToRgb(h, s, l) {
  const k = (n) => (n + h / 30) % 12;
  const a = s * Math.min(l, 1 - l);
  const f = (n) => l - a * Math.max(-1, Math.min(k(n) - 3, Math.min(9 - k(n), 1)));
  return [
    Math.round(255 * f(0)),
    Math.round(255 * f(8)),
    Math.round(255 * f(4)),
  ];
}

/**
 * Generate a deterministic "plasma" style image from a text prompt.
 * Returns a PNG Buffer. No external services or secrets required.
 */
export function generateImage(prompt, { width = 512, height = 512 } = {}) {
  const seed = hashSeed(prompt || "cursor");
  const rand = mulberry32(seed);

  // Derive wave + color parameters from the seeded PRNG.
  const freqA = 2 + rand() * 8;
  const freqB = 2 + rand() * 8;
  const freqC = 2 + rand() * 8;
  const phase = rand() * Math.PI * 2;
  const hueBase = rand() * 360;
  const hueRange = 60 + rand() * 180;
  const sat = 0.55 + rand() * 0.35;

  const png = new PNG({ width, height });

  for (let y = 0; y < height; y++) {
    const ny = y / height;
    for (let x = 0; x < width; x++) {
      const nx = x / width;

      const v =
        Math.sin(nx * freqA + phase) +
        Math.sin(ny * freqB + phase) +
        Math.sin((nx + ny) * freqC * 0.5) +
        Math.sin(Math.hypot(nx - 0.5, ny - 0.5) * freqA * 2);

      const t = (v + 4) / 8; // normalize roughly to [0,1]
      const hue = (hueBase + t * hueRange) % 360;
      const light = 0.35 + 0.4 * t;
      const [r, g, b] = hslToRgb(hue, sat, light);

      const idx = (width * y + x) << 2;
      png.data[idx] = r;
      png.data[idx + 1] = g;
      png.data[idx + 2] = b;
      png.data[idx + 3] = 255;
    }
  }

  return PNG.sync.write(png);
}
