// news-image-20261203 entry: a front page summing up Thursday
// 3 December 2026, drawn offline by build_image.py into the entry.png
// beside this file. This program copies those exact bytes to
// /output/entry.png. No network, no dependencies, no randomness:
// every run writes the same bytes.
//
// Local check: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
const src = new URL('./entry.png', import.meta.url);
const dst = join(outDir, 'entry.png');
copyFileSync(src, dst);

// Self-check (stderr only, never changes the output): the copied file
// must be a PNG of at most 1 MiB, or the gate will refuse it.
const buf = readFileSync(dst);
const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!buf.subarray(0, 8).equals(pngMagic)) console.error('main.ts: entry.png is not a PNG');
if (statSync(dst).size > 1048576) console.error('main.ts: entry.png is over 1 MiB');
console.error(`main.ts: wrote entry.png (${statSync(dst).size} bytes)`);
