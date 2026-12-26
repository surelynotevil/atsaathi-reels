// Bundle once, render every job: node render.mjs jobs.json
// jobs.json: [{ id, props, out, cover }]  (paths relative to this folder)
import { bundle } from "@remotion/bundler";
import { renderMedia, renderStill, selectComposition } from "@remotion/renderer";
import fs from "node:fs";
import path from "node:path";

const jobs = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const browserExecutable = process.env.CHROME_PATH || null;
// two entry points: src/ (Reels up to 4 Jan 2027) and src2/ (the new style); each is bundled only if a job needs it
const urls = {};
const serve = async (entry) => (urls[entry] ??= await bundle({ entryPoint: path.resolve(entry), publicDir: path.resolve("public") }));
for (const j of jobs) {
  const t = Date.now();
  const serveUrl = await serve(j.entry || "src/index.ts");
  const composition = await selectComposition({ serveUrl, id: "Reel", inputProps: j.props, browserExecutable });
  if (!j.stillsOnly) await renderMedia({ composition, serveUrl, codec: "h264", crf: 23, audioCodec: "aac", outputLocation: j.out, inputProps: j.props,
    browserExecutable, concurrency: Number(process.env.CONCURRENCY || 0) || null, ...(j.frames ? { frameRange: j.frames } : {}) });
  for (const [n, f] of (j.stills || []).entries()) await renderStill({ composition, serveUrl, output: `${j.out}.${n}.png`, inputProps: j.props, frame: Math.min(f, composition.durationInFrames - 1), scale: 0.25, browserExecutable });
  if (j.cover) await renderStill({ composition, serveUrl, output: j.cover, inputProps: j.props, frame: Math.round(j.coverFrame ?? 30), imageFormat: "jpeg", browserExecutable });
  console.log(`rendered ${j.id} in ${((Date.now() - t) / 1000).toFixed(0)}s`);
}
