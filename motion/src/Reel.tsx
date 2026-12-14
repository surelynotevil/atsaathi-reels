import React, { useEffect, useState } from "react";
import { AbsoluteFill, Audio, Img, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import "@fontsource/poppins/400.css";
import "@fontsource/poppins/600.css";
import "@fontsource/poppins/700.css";

// ---------- types ----------
export type Line = { text: string; beat?: string; startMs: number; endMs: number };
export type Page = { text: string; words: { w: string; startMs: number; endMs: number }[]; startMs: number; endMs: number; line: number };
export type ReelProps = {
  id: string;
  design: "myth" | "six" | "scan" | "ba";
  durationMs: number;
  audio: string;            // file under public/, e.g. audio/2026-12-20-0847.wav ("" = silent preview)
  hook: string;             // big text for the first ~2 s
  lines: Line[];
  pages: Page[];
  data: any;                // design-specific, see each stage
};

// ---------- brand ----------
const INDIGO = "#2F2A8F", DEEP = "#1d1960", ORANGE = "#F28C28", LAV = "#E1DFFF", WHITE = "#ffffff";
const GREEN = "#1D9E75", RED = "#E24B4A";
const FONT = "Poppins, sans-serif";

// beat helpers: when does the line with this beat start / end
const beatAt = (p: ReelProps, beat: string) => { const l = p.lines.find((x) => x.beat === beat); return l ? l.startMs : Infinity; };
const beatEnd = (p: ReelProps, beat: string) => { const l = p.lines.find((x) => x.beat === beat); return l ? l.endMs : Infinity; };
const pop = (frame: number, fps: number, atMs: number) => (atMs === Infinity ? 0 : spring({ frame: frame - (atMs / 1000) * fps, fps, config: { damping: 14, stiffness: 140 } }));
const clamp = { extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const };

// ---------- background ----------
const DOTS = Array.from({ length: 22 }, (_, i) => { const r = (k: number) => { const x = Math.sin((i + k) * 12.9898 + 78.233) * 43758.5453; return x - Math.floor(x); }; return { x: r(1) * 1080, y: r(2) * 1920, s: 6 + r(3) * 14, v: 0.3 + r(4) }; });
const Bg: React.FC<{ t: number }> = ({ t }) => (
  <AbsoluteFill style={{ background: DEEP }}>
    <svg width={1080} height={1920} style={{ position: "absolute" }}>
      {Array.from({ length: 28 }, (_, i) => <line key={"h" + i} x1={0} x2={1080} y1={i * 72} y2={i * 72} stroke="rgba(225,223,255,.05)" strokeWidth={2} />)}
      {Array.from({ length: 16 }, (_, i) => <line key={"v" + i} y1={0} y2={1920} x1={i * 72} x2={i * 72} stroke="rgba(225,223,255,.05)" strokeWidth={2} />)}
      {DOTS.map((d, i) => <circle key={i} cx={d.x} cy={(d.y - t * 18 * d.v + 1920) % 1920} r={d.s / 2} fill={i % 4 === 0 ? ORANGE : LAV} opacity={0.12} />)}
    </svg>
    <div style={{ position: "absolute", width: 900, height: 900, borderRadius: "50%", left: -420, top: -380, background: INDIGO, opacity: 0.7 }} />
    <div style={{ position: "absolute", width: 700, height: 700, borderRadius: "50%", right: -380, bottom: -260, background: INDIGO, opacity: 0.5 }} />
  </AbsoluteFill>
);

const Brand: React.FC = () => (
  <div style={{ position: "absolute", top: 70, left: 0, right: 0, display: "flex", justifyContent: "center", alignItems: "center", gap: 18 }}>
    <Img src={staticFile("mark.svg")} style={{ width: 70, height: 70, background: WHITE, borderRadius: 16, padding: 4 }} />
    <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 46, color: WHITE, letterSpacing: 0.5 }}>ATS<span style={{ color: ORANGE }}>aathi</span></div>
  </div>
);

// ---------- hook (first line) ----------
const Hook: React.FC<{ p: ReelProps; frame: number; fps: number }> = ({ p, frame, fps }) => {
  const end = p.lines[0]?.endMs ?? 2000;
  const ms = (frame / fps) * 1000;
  if (ms > end + 400) return null;
  const s = pop(frame, fps, 0);
  const out = interpolate(ms, [end, end + 400], [1, 0], clamp);
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", padding: 80, opacity: out }}>
      <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 92, lineHeight: 1.15, color: WHITE, textAlign: "center", transform: `scale(${0.7 + 0.3 * s})` }}>
        {p.hook.split("|").map((part, i) => <div key={i} style={{ color: i % 2 ? ORANGE : WHITE }}>{part}</div>)}
      </div>
      <div style={{ marginTop: 40, width: interpolate(ms, [0, end], [0, 640], clamp), height: 12, borderRadius: 6, background: ORANGE }} />
    </AbsoluteFill>
  );
};

// ---------- subtitles ----------
const Subs: React.FC<{ p: ReelProps; ms: number }> = ({ p, ms }) => {
  const pg = p.pages.find((x) => ms >= x.startMs && ms < x.endMs + 250);
  if (!pg || pg.line === 0) return null;
  return (
    <div style={{ position: "absolute", left: 60, right: 60, bottom: 250, textAlign: "center", fontFamily: FONT, fontWeight: 700, fontSize: 58, lineHeight: 1.25, color: WHITE }}>
      {pg.words.map((w, i) => (
        <span key={i} style={{ color: ms >= w.startMs && ms < w.endMs ? ORANGE : WHITE, marginRight: 16, display: "inline-block" }}>{w.w}</span>
      ))}
    </div>
  );
};

const Progress: React.FC<{ ms: number; total: number }> = ({ ms, total }) => (
  <div style={{ position: "absolute", left: 60, right: 60, bottom: 170, height: 10, borderRadius: 5, background: "rgba(225,223,255,.15)" }}>
    <div style={{ width: `${Math.min(100, (100 * ms) / total)}%`, height: "100%", borderRadius: 5, background: ORANGE }} />
  </div>
);

// ---------- end card ----------
const Cta: React.FC<{ p: ReelProps; frame: number; fps: number }> = ({ p, frame, fps }) => {
  const at = beatAt(p, "cta");
  if (at === Infinity || (frame / fps) * 1000 < at) return null;
  const s = pop(frame, fps, at);
  return (
    <AbsoluteFill style={{ background: `rgba(29,25,96,${0.94 * s})`, justifyContent: "center", alignItems: "center" }}>
      <div style={{ transform: `scale(${0.8 + 0.2 * s})`, opacity: s, display: "flex", flexDirection: "column", alignItems: "center" }}>
        <Img src={staticFile("mark.svg")} style={{ width: 200, height: 200, background: WHITE, borderRadius: 40, padding: 10 }} />
        <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 80, color: WHITE, marginTop: 40 }}>ATS<span style={{ color: ORANGE }}>aathi</span></div>
        <div style={{ fontFamily: FONT, fontWeight: 600, fontSize: 52, color: LAV, marginTop: 20 }}>Free ATS resume check</div>
        <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 60, color: DEEP, background: ORANGE, borderRadius: 24, padding: "18px 44px", marginTop: 50 }}>atsaathi.com</div>
        <div style={{ fontFamily: FONT, fontWeight: 400, fontSize: 40, color: LAV, marginTop: 30 }}>Link in bio</div>
      </div>
    </AbsoluteFill>
  );
};

// ---------- shared bits ----------
const Card: React.FC<{ style?: React.CSSProperties; children: React.ReactNode }> = ({ style, children }) => (
  <div style={{ background: WHITE, borderRadius: 32, padding: 44, fontFamily: FONT, color: DEEP, ...style }}>{children}</div>
);
const Label: React.FC<{ bg: string; children: React.ReactNode }> = ({ bg, children }) => (
  <div style={{ display: "inline-block", background: bg, color: WHITE, fontWeight: 700, fontSize: 36, letterSpacing: 3, borderRadius: 14, padding: "8px 24px", marginBottom: 22 }}>{children}</div>
);
const Bar: React.FC<{ w: number; c?: string; h?: number }> = ({ w, c = LAV, h = 18 }) => <div style={{ width: `${w}%`, height: h, borderRadius: h / 2, background: c, margin: "12px 0" }} />;
const stageIn = (frame: number, fps: number, p: ReelProps) => pop(frame, fps, p.lines[1]?.startMs ?? 2000);

// ---------- design 4: myth vs fact ----------
const Myth: React.FC<{ p: ReelProps; frame: number; fps: number; ms: number }> = ({ p, frame, fps, ms }) => {
  const d = p.data, m = pop(frame, fps, beatAt(p, "myth")), f = pop(frame, fps, beatAt(p, "fact")), tp = pop(frame, fps, beatAt(p, "tip"));
  return (
    <div style={{ display: "flex", flexDirection: "column", gap: 44 }}>
      <Card style={{ opacity: m * (1 - 0.45 * f), transform: `translateY(${(1 - m) * 80}px) rotate(${-2 * f}deg)` }}>
        <Label bg={RED}>MYTH</Label>
        <div style={{ fontSize: 64, fontWeight: 600, lineHeight: 1.25, textDecoration: f > 0.5 ? "line-through" : "none", textDecorationColor: RED, textDecorationThickness: 6 }}>{d.myth}</div>
      </Card>
      <Card style={{ background: INDIGO, color: WHITE, border: `4px solid ${ORANGE}`, opacity: f, transform: `translateX(${(1 - f) * 600}px)` }}>
        <Label bg={ORANGE}>FACT</Label>
        <div style={{ fontSize: 64, fontWeight: 600, lineHeight: 1.25 }}>{d.fact}</div>
      </Card>
      <div style={{ opacity: tp, transform: `scale(${0.8 + 0.2 * tp})`, background: ORANGE, borderRadius: 24, padding: "26px 36px", fontFamily: FONT, fontWeight: 700, fontSize: 50, color: DEEP }}>
        Do this: {d.tip}
      </div>
    </div>
  );
};

// ---------- design 3: 6-second test ----------
const SECTIONS: [string, string][] = [["name", "Name and contact"], ["summary", "Summary"], ["titles", "Job titles"], ["companies", "Companies"], ["dates", "Dates"], ["numbers", "Numbers in bullets"], ["skills", "Skills"], ["education", "Education"]];
const Six: React.FC<{ p: ReelProps; frame: number; fps: number; ms: number }> = ({ p, frame, fps, ms }) => {
  const d = p.data, s = stageIn(frame, fps, p);
  const tAt = beatAt(p, "timer");
  const left = tAt === Infinity ? 6 : Math.max(0, 6 - (ms - tAt) / 1000);
  const lit = (k: string) => (d.highlight || []).includes(k) ? pop(frame, fps, beatAt(p, "hl")) : 0;
  const bad = (k: string) => (d.weak || []).includes(k) ? pop(frame, fps, beatAt(p, "weak")) : 0;
  return (
    <div style={{ opacity: s, transform: `translateY(${(1 - s) * 60}px)` }}>
      <div style={{ display: "flex", alignItems: "center", gap: 30, marginBottom: 30 }}>
        <div style={{ width: 170, height: 170, borderRadius: "50%", border: `12px solid ${ORANGE}`, display: "grid", placeItems: "center", fontFamily: FONT, fontWeight: 700, fontSize: 72, color: WHITE }}>{Math.ceil(left)}s</div>
        <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 60, lineHeight: 1.2, color: WHITE, flex: 1 }}>{d.title}</div>
      </div>
      <Card style={{ padding: 36 }}>
        {SECTIONS.map(([k, label]) => {
          const L = lit(k), B = bad(k);
          return (
            <div key={k} style={{ display: "flex", alignItems: "center", gap: 20, padding: "16px 18px", borderRadius: 16, margin: "8px 0",
              background: B > 0.5 ? "#FCEBEB" : L > 0.5 ? "#FDE3C8" : "transparent", border: `3px solid ${B > 0.5 ? RED : L > 0.5 ? ORANGE : "transparent"}` }}>
              <div style={{ width: 300, fontSize: 38, fontWeight: 600, color: L > 0.5 || B > 0.5 ? DEEP : "#8b88b8" }}>{label}</div>
              <div style={{ flex: 1 }}><Bar w={k === "summary" || k === "numbers" ? 95 : 60} c={L > 0.5 ? ORANGE : B > 0.5 ? "#F7C1C1" : LAV} h={16} /></div>
            </div>
          );
        })}
      </Card>
    </div>
  );
};

// ---------- design 1: live scan ----------
const Scan: React.FC<{ p: ReelProps; frame: number; fps: number; ms: number }> = ({ p, frame, fps, ms }) => {
  const d = p.data, s = stageIn(frame, fps, p);
  const fAt = beatAt(p, "found"), fEnd = beatEnd(p, "found"), mAt = beatAt(p, "missing"), mEnd = beatEnd(p, "missing"), sc = beatAt(p, "score");
  const found: string[] = d.found || [], missing: string[] = d.missing || [];
  const shown = (i: number, n: number, a: number, b: number) => a !== Infinity && ms >= a + ((b - a) * i) / Math.max(n, 1);
  const score = Math.round(sc === Infinity ? d.scoreFrom : interpolate(ms, [sc, sc + 1800], [d.scoreFrom, d.scoreTo], clamp));
  const fixed = sc !== Infinity && ms > sc + 900;
  const scanY = 40 + ((ms / 1000) * 260) % 640;
  return (
    <div style={{ opacity: s, transform: `translateY(${(1 - s) * 60}px)` }}>
      <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 60, color: WHITE, marginBottom: 24 }}>{d.role} <span style={{ color: ORANGE }}>resume scan</span></div>
      <Card style={{ position: "relative", overflow: "hidden", padding: 40, minHeight: 640 }}>
        <Bar w={45} c={DEEP} h={24} /><Bar w={70} /><Bar w={90} /><Bar w={60} />
        <div style={{ display: "flex", flexWrap: "wrap", gap: 16, marginTop: 30 }}>
          {found.map((k, i) => shown(i, found.length, fAt, fEnd) && (
            <div key={"f" + i} style={{ background: "#E1F5EE", color: "#085041", border: `3px solid ${GREEN}`, borderRadius: 18, padding: "14px 26px", fontSize: 44, fontWeight: 600 }}>✓ {k}</div>))}
          {missing.map((k, i) => shown(i, missing.length, mAt, mEnd) && (
            <div key={"m" + i} style={{ background: fixed ? "#E1F5EE" : "#FCEBEB", color: fixed ? "#085041" : "#791F1F", border: `3px ${fixed ? "solid" : "dashed"} ${fixed ? GREEN : RED}`, borderRadius: 18, padding: "14px 26px", fontSize: 44, fontWeight: 600 }}>{fixed ? "✓" : "✗"} {k}</div>))}
        </div>
        {sc === Infinity || ms < sc ? <div style={{ position: "absolute", left: 0, right: 0, top: scanY, height: 8, background: ORANGE, opacity: 0.85 }} /> : null}
      </Card>
      <div style={{ display: "flex", justifyContent: "center", alignItems: "baseline", gap: 20, marginTop: 30, fontFamily: FONT, color: WHITE }}>
        <span style={{ fontSize: 44, fontWeight: 600 }}>ATS match</span>
        <span style={{ fontSize: 110, fontWeight: 700, color: score >= 75 ? "#5DCAA5" : score >= 55 ? ORANGE : "#F09595" }}>{score}%</span>
      </div>
    </div>
  );
};

// ---------- design 2: before and after ----------
const BA: React.FC<{ p: ReelProps; frame: number; fps: number; ms: number }> = ({ p, frame, fps, ms }) => {
  const d = p.data, b = pop(frame, fps, beatAt(p, "before")), a = pop(frame, fps, beatAt(p, "after"));
  const aAt = beatAt(p, "after"), aEnd = Math.max(beatEnd(p, "after"), aAt + 3000);
  const after: string[] = d.after || [];
  const sc = Math.round(aAt === Infinity ? d.scoreFrom : interpolate(ms, [aAt, aEnd], [d.scoreFrom, d.scoreTo], clamp));
  return (
    <div style={{ fontFamily: FONT }}>
      <div style={{ fontWeight: 700, fontSize: 60, color: WHITE, marginBottom: 30 }}>{d.title}</div>
      <Card style={{ border: `5px solid ${RED}`, padding: 34, opacity: b * (1 - 0.55 * a), transform: `scale(${1 - 0.06 * a})` }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}><Label bg={RED}>BEFORE</Label><span style={{ fontSize: 44, fontWeight: 700, color: RED }}>{d.scoreFrom}%</span></div>
        {(d.before || []).map((x: string, i: number) => <div key={i} style={{ fontSize: 42, lineHeight: 1.35, margin: "10px 0", color: "#501313" }}>• {x}</div>)}
      </Card>
      <Card style={{ border: `5px solid ${GREEN}`, padding: 34, marginTop: 30, opacity: a, transform: `translateY(${(1 - a) * 200}px)` }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}><Label bg={GREEN}>AFTER</Label><span style={{ fontSize: 44, fontWeight: 700, color: GREEN }}>{sc}%</span></div>
        {after.map((x, i) => aAt !== Infinity && ms >= aAt + (i * (aEnd - aAt)) / Math.max(after.length, 1) && (
          <div key={i} style={{ fontSize: 42, lineHeight: 1.35, margin: "10px 0", color: "#04342C" }}>• {x}</div>))}
      </Card>
    </div>
  );
};

// ---------- the Reel ----------
export const Reel: React.FC<ReelProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const ms = (frame / fps) * 1000;
  const [h] = useState(() => delayRender("fonts"));
  useEffect(() => { document.fonts.ready.then(() => continueRender(h)); }, [h]);
  const Stage = { myth: Myth, six: Six, scan: Scan, ba: BA }[p.design];
  const showStage = ms >= (p.lines[0]?.endMs ?? 2000);
  return (
    <AbsoluteFill>
      <Bg t={frame / fps} />
      <Brand />
      {showStage ? <div style={{ position: "absolute", top: 190, bottom: 420, left: 64, right: 64, display: "flex", flexDirection: "column", justifyContent: "center" }}><Stage p={p} frame={frame} fps={fps} ms={ms} /></div> : null}
      <Hook p={p} frame={frame} fps={fps} />
      <Subs p={p} ms={ms} />
      <Progress ms={ms} total={p.durationMs} />
      <Cta p={p} frame={frame} fps={fps} />
      {p.audio ? <Audio src={staticFile(p.audio)} /> : null}
    </AbsoluteFill>
  );
};
