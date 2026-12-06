// SPDX-License-Identifier: MIT
// news-image-20261206: copy the front-page image to the output directory.
// The image is drawn by draw.py (PIL) and stored as entry.png in this repo;
// this program only copies it, so both runs write identical bytes.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
