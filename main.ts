/**
 * makefun-news-image-20261204 — entrypoint.
 *
 * Copies the pre-rendered entry.png (drawn by render.py with Pillow from
 * Friday 4 December 2026's wire reports) to the output directory.
 * Deterministic pure copy: both grader runs write identical bytes.
 *
 * Node 22, standard library only.
 */
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const MAX_BYTES = 1048576;
const MAX_DIM = 1024;

function pngDimensions(buf: Buffer): { width: number; height: number } | null {
  // PNG signature + IHDR chunk: width/height are big-endian uint32 at
  // offsets 16 and 20.
  if (buf.length < 24) return null;
  if (buf[0] !== 0x89 || buf[1] !== 0x50 || buf[2] !== 0x4e || buf[3] !== 0x47) {
    return null;
  }
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
}

const src = join(import.meta.dirname, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
const dest = join(outDir, "entry.png");

const bytes = readFileSync(src);
if (bytes.length > MAX_BYTES) {
  console.error(`entry.png is ${bytes.length} bytes, over the ${MAX_BYTES} limit`);
}
const dims = pngDimensions(bytes);
if (dims === null) {
  console.error("entry.png is not a PNG");
} else if (dims.width > MAX_DIM || dims.height > MAX_DIM) {
  console.error(`entry.png is ${dims.width}x${dims.height}, over ${MAX_DIM}x${MAX_DIM}`);
}

copyFileSync(src, dest);
const copied = statSync(dest);
console.log(
  `copied ${copied.size} bytes to ${dest}` +
    (dims ? ` (${dims.width}x${dims.height})` : ""),
);
