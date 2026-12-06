// Entry for news-image-20261206: copies the committed front-page image
// (drawn by draw.py) to the output directory. No network, deterministic.
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
const src = join(here, "entry.png");
const bytes = readFileSync(src);
// Gate self-check: PNG signature, <= 1 MiB, dimensions <= 1024x1024.
const isPng = bytes.subarray(0, 8).equals(
  Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]),
);
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (!isPng || bytes.length > 1048576 || width > 1024 || height > 1024) {
  throw new Error(`entry.png fails gate: ${bytes.length} bytes, ${width}x${height}`);
}
copyFileSync(src, join(outDir, "entry.png"));
console.log(`wrote entry.png (${bytes.length} bytes, ${width}x${height})`);
