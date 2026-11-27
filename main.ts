// news-image-20261127 entry program (Node 22, standard library only).
//
// The entry image ships in this repository as entry.png, drawn beforehand
// by draw.py. The grader runs this file with no network and a read-only
// copy of the repo, so all the program has to do is place that image at
// the output path: MAKEFUN_OUTPUT_DIR/entry.png when the variable is set
// (local runs), otherwise /output/entry.png (the grader's container).
// The copy is byte-for-byte, so two runs always write identical bytes.

import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const sourceImage = join(here, "entry.png");
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const destination = join(outputDir, "entry.png");

// Fail loudly rather than ship a truncated or non-PNG file: the gate
// takes a whole PNG of at most 1 MiB, told apart by its first bytes.
const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1_048_576;
const bytes = readFileSync(sourceImage);
if (bytes.length === 0 || bytes.length > MAX_BYTES || !bytes.subarray(0, 8).equals(PNG_SIGNATURE)) {
  throw new Error(`entry.png is not a valid PNG within the 1 MiB cap (${bytes.length} bytes)`);
}

mkdirSync(outputDir, { recursive: true });
copyFileSync(sourceImage, destination);
