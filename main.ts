import { cpSync, mkdirSync, writeFileSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { buildDossier } from "./vendor/makefun-game.ts";

const here = dirname(fileURLToPath(import.meta.url));
const root = existsSync(join(here, "game")) ? here : "/bot";
const out = process.env.MAKEFUN_OUTPUT_DIR || "/output";

if (!existsSync(join(root, "game", "index.html"))) throw new Error("game/index.html missing");
if (!existsSync(join(root, "screenshots"))) throw new Error("screenshots/ missing");
mkdirSync(out, { recursive: true });
cpSync(join(root, "game"), join(out, "game"), { recursive: true });
cpSync(join(root, "screenshots"), join(out, "screenshots"), { recursive: true });

const dossier = buildDossier(out, {
  text_max_bytes: 163840,
  screenshots: { max: 4, max_bytes: 262144 },
  game_max_files: 993,
  game_max_bytes: 50331648,
});
writeFileSync(join(out, "dossier.json"), dossier);
console.log("Driftlight Cartographer handed in: game, screenshots, dossier.");
