// ATSaathi Reels, 2027 style (content reset, 26 Dec 2026). A separate entry point: src/ is untouched, so older Reels keep their hash.
// The scene is on screen from frame 0, two voices talk, something moves all the time, and the last moment fades back into the first (loop).
// Everything is driven by actions: each spoken line carries `do: [{k, ...}]`, which fire from the line's start (160 ms apart, or `after` ms).
import React, { useEffect, useState } from "react";
import { AbsoluteFill, Audio, Img, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import "@fontsource/poppins/400.css";
import "@fontsource/poppins/600.css";
import "@fontsource/poppins/700.css";

export type Act = { k: string; at: number; [x: string]: any };
export type Word = { w: string; startMs: number; endMs: number };
export type StudioProps = { id: string; design: string; tag: string; durationMs: number; audio: string; acts: Act[]; pages: { words: Word[]; startMs: number; endMs: number }[]; data: any };

const INDIGO = "#2F2A8F", DEEP = "#15124a", ORANGE = "#F28C28", LAV = "#E1DFFF", WHITE = "#fff", INK = "#1b1846", GREEN = "#16A34A", RED = "#E11D48";
const FONT = "Poppins, sans-serif";
const clamp = { extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const };
const FPS = 30;
const pop = (ms: number, at: number, damping = 14) => (at <= 0 ? 1 : ms < at ? 0 : spring({ frame: ((ms - at) / 1000) * FPS, fps: FPS, config: { damping, stiffness: 170 } }));
const fade = (ms: number, a: number, d = 250) => interpolate(ms, [a, a + d], [0, 1], clamp);
type P = { p: StudioProps; ms: number };
const on = (p: StudioProps, ms: number, k: string) => p.acts.filter((a) => a.k === k && ms >= a.at);
const last = <T,>(x: T[]) => x[x.length - 1];

// ---------- frame ----------
const Bg: React.FC<{ ms: number }> = ({ ms }) => {
  const t = ms / 1000;
  return (
    <AbsoluteFill style={{ background: `linear-gradient(170deg, #1d1960, ${DEEP})` }}>
      <div style={{ position: "absolute", width: 1100, height: 1100, borderRadius: "50%", left: -420 + 130 * Math.sin(t * 0.9), top: -300 + 90 * Math.cos(t * 0.7), background: "radial-gradient(circle, rgba(86,78,220,.55), transparent 68%)" }} />
      <div style={{ position: "absolute", width: 1000, height: 1000, borderRadius: "50%", right: -420 + 120 * Math.cos(t * 0.8), bottom: -160 + 110 * Math.sin(t * 0.6), background: "radial-gradient(circle, rgba(242,140,40,.28), transparent 66%)" }} />
    </AbsoluteFill>
  );
};
const Top: React.FC<{ tag: string }> = ({ tag }) => (
  <div style={{ position: "absolute", top: 138, left: 60, right: 60, display: "flex", justifyContent: "space-between", alignItems: "center", fontFamily: FONT }}>
    <div style={{ background: ORANGE, color: INK, fontWeight: 700, fontSize: 34, borderRadius: 34, padding: "9px 28px" }}>{tag}</div>
    <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
      <Img src={staticFile("mark.svg")} style={{ width: 52, height: 52, background: WHITE, borderRadius: 13, padding: 3 }} />
      <span style={{ color: WHITE, fontWeight: 700, fontSize: 36 }}>ATS<span style={{ color: ORANGE }}>aathi</span></span>
    </div>
  </div>
);
const Subs: React.FC<P> = ({ p, ms }) => {
  const g = p.pages.find((x) => ms >= x.startMs && ms < x.endMs + 120);
  if (!g || bigOn(p, ms)) return null;
  const s = 0.92 + 0.08 * pop(ms, Math.max(1, g.startMs));
  return (
    <div style={{ position: "absolute", left: 50, right: 50, top: 1448, textAlign: "center", fontFamily: FONT, fontWeight: 700, fontSize: 66, lineHeight: 1.15, transform: `scale(${s})`, textShadow: "0 4px 18px rgba(0,0,0,.55)" }}>
      {g.words.map((w, i) => <span key={i} style={{ color: ms >= w.startMs && ms < w.endMs ? ORANGE : WHITE, marginRight: 15, display: "inline-block" }}>{w.w}</span>)}
    </div>
  );
};
const Stamp: React.FC<P & { top?: number }> = ({ p, ms, top = 250 }) => {
  const s = last(on(p, ms, "stamp"));
  if (!s || ms > s.at + (s.hold || 2200)) return null;
  const q = pop(ms, s.at, 11), good = s.good !== false;
  return (
    <div style={{ position: "absolute", top, left: 0, right: 0, display: "flex", justifyContent: "center", zIndex: 9 }}>
      <div style={{ transform: `scale(${2.2 - 1.2 * q}) rotate(${good ? -4 : 5}deg)`, opacity: Math.min(1, q * 1.4), background: good ? GREEN : RED, color: WHITE, fontFamily: FONT, fontWeight: 700, fontSize: 62, borderRadius: 26, padding: "14px 46px", boxShadow: "0 18px 50px rgba(0,0,0,.45)", border: "6px solid rgba(255,255,255,.9)" }}>{s.text}</div>
    </div>
  );
};
const BIG_TOP: Record<string, number> = { chat: 262, resume: 1000, twocol: 262, count: 1390 };
const bigOn = (p: StudioProps, ms: number) => { const b = last(on(p, ms, "big")); return b && ms > b.at + 60; };
const Big: React.FC<P> = ({ p, ms }) => {   // closing question or headline over the stage
  const b = last(on(p, ms, "big"));
  if (!b || (b.hold && ms > b.at + b.hold)) return null;
  const q = pop(ms, b.at);
  return (
    <div style={{ position: "absolute", top: BIG_TOP[p.design] ?? 1120, left: 50, right: 50, display: "flex", justifyContent: "center", zIndex: 8 }}>
      <div style={{ transform: `translateY(${(1 - q) * 90}px) scale(${0.85 + 0.15 * q})`, opacity: q, background: INDIGO, border: `6px solid ${ORANGE}`, color: WHITE, borderRadius: 36, padding: "34px 44px", fontFamily: FONT, fontWeight: 700, fontSize: 68, lineHeight: 1.14, textAlign: "center", boxShadow: "0 26px 70px rgba(0,0,0,.55)" }}>{b.text}</div>
    </div>
  );
};
const Countdown: React.FC<P & { top?: number }> = ({ p, ms, top = 850 }) => {
  const c = last(on(p, ms, "timer"));
  if (!c) return null;
  const el = (ms - c.at) / 1000, left = c.n - Math.floor(el / 0.75);
  if (left <= 0) return null;
  const f = (el / 0.75) % 1;
  return (
    <div style={{ position: "absolute", top, left: 0, right: 0, display: "flex", justifyContent: "center", zIndex: 7 }}>
      <div style={{ width: 210, height: 210, borderRadius: "50%", background: ORANGE, display: "grid", placeItems: "center", fontFamily: FONT, fontWeight: 700, fontSize: 124, color: INK, transform: `scale(${1.22 - 0.22 * Math.min(1, f * 3)})`, boxShadow: `0 0 0 ${14 + 26 * f}px rgba(242,140,40,${0.35 * (1 - f)})` }}>{left}</div>
    </div>
  );
};

// ---------- phone chat ----------
const Person: React.FC<{ c: string; s?: number }> = ({ c, s = 84 }) => (
  <svg width={s} height={s} viewBox="0 0 84 84"><circle cx="42" cy="42" r="42" fill={c} /><circle cx="42" cy="33" r="15" fill={INK} /><path d="M12 76a30 26 0 0 1 60 0z" fill={INK} /></svg>
);
const Chat: React.FC<P> = ({ p, ms }) => {
  const d = p.data;
  const items = p.acts.filter((a) => ["in", "out", "better", "note", "means"].includes(a.k) && ms >= a.at).slice(-4);
  const only = items.length < 2;
  const strikes = on(p, ms, "strike");
  const typing = p.acts.find((a) => a.k === "in" && a.at > 0 && ms < a.at && ms > a.at - 520);
  const m = last(on(p, ms, "meter"));
  return (
    <div style={{ position: "absolute", inset: 0, background: "#F4F3FC", borderRadius: 54, border: `10px solid ${INK}`, overflow: "hidden", fontFamily: FONT, boxShadow: "0 30px 80px rgba(0,0,0,.45)" }}>
      <div style={{ height: 128, background: INDIGO, display: "flex", alignItems: "center", gap: 22, padding: "0 32px", color: WHITE, position: "relative", zIndex: 3 }}>
        <Person c={LAV} /><div><div style={{ fontWeight: 700, fontSize: 42, lineHeight: 1.1 }}>{d.who || "HR"}</div><div style={{ fontSize: 27, opacity: 0.8 }}>{typing ? "typing…" : d.sub || "online"}</div></div>
        <div style={{ marginLeft: "auto", fontSize: 32, fontWeight: 600, opacity: 0.85 }}>{d.time || "11:42"}</div>
      </div>
      <div style={{ position: "absolute", left: 28, right: 28, bottom: m ? 250 : 36, top: 128, display: "flex", flexDirection: "column", justifyContent: "center", gap: 26 }}>
        {items.map((a, i) => {
          const q = pop(ms, a.at), me = a.k === "out" || a.k === "better";
          const hit = a.k === "out" ? strikes.find((s) => s.at >= a.at && !items.slice(i + 1).some((b) => b.k === "out" && b.at <= s.at)) : undefined;
          const h = hit ? fade(ms, hit.at, 300) : 0;
          if (a.k === "note" || a.k === "means")
            return <div key={i} style={{ alignSelf: "center", maxWidth: 850, background: a.k === "means" ? INK : "#FFF1DF", color: a.k === "means" ? WHITE : "#7a3d00", border: `4px solid ${ORANGE}`, borderRadius: 26, padding: "18px 32px", fontWeight: 700, fontSize: 56, lineHeight: 1.2, textAlign: "center", transform: `scale(${0.7 + 0.3 * q})`, opacity: q }}>{a.k === "means" ? <><span style={{ color: ORANGE, fontSize: 31 }}>MATLAB</span><br /></> : null}{a.text}</div>;
          return (
            <div key={i} style={{ alignSelf: me ? "flex-end" : "flex-start", maxWidth: only ? 850 : 800, position: "relative", transformOrigin: me ? "100% 100%" : "0 100%", transform: `scale(${0.6 + 0.4 * q}) translateX(${hit ? 7 * Math.sin((ms - hit.at) / 28) * Math.max(0, 1 - (ms - hit.at) / 400) : 0}px)`, opacity: q, background: a.k === "better" ? GREEN : me ? (h > 0.5 ? "#FDE4EA" : INDIGO) : WHITE, color: a.k === "better" ? WHITE : me ? (h > 0.5 ? RED : WHITE) : INK, borderRadius: 34, borderBottomRightRadius: me ? 8 : 34, borderBottomLeftRadius: me ? 34 : 8, padding: "22px 32px", fontWeight: 600, fontSize: only ? 88 : 56, lineHeight: 1.18, boxShadow: "0 8px 22px rgba(20,16,70,.14)", border: h > 0.5 ? `4px solid ${RED}` : "4px solid transparent" }}>
              {a.text}
              {h > 0 ? <div style={{ position: "absolute", left: 18, top: "50%", height: 8, borderRadius: 4, background: RED, width: `calc(${h * 100}% - 36px)`, transform: "rotate(-2deg)" }} /> : null}
              {a.k === "better" ? <div style={{ fontSize: 27, opacity: 0.9, marginTop: 4 }}>✓ Say this</div> : null}
            </div>
          );
        })}
        {typing ? <div style={{ alignSelf: "flex-start", background: WHITE, borderRadius: 30, padding: "24px 32px", display: "flex", gap: 12 }}>{[0, 1, 2].map((i) => <div key={i} style={{ width: 18, height: 18, borderRadius: 9, background: "#9a97c9", transform: `translateY(${-9 * Math.max(0, Math.sin(ms / 90 - i))}px)` }} />)}</div> : null}
      </div>
      {m ? <Meter a={m} ms={ms} /> : null}
    </div>
  );
};
const Meter: React.FC<{ a: Act; ms: number }> = ({ a, ms }) => {   // your ask against the budget; numbers are an example
  const q = fade(ms, a.at, 900);
  return (
    <div style={{ position: "absolute", left: 28, right: 28, bottom: 30, height: 190, background: WHITE, borderRadius: 30, padding: "20px 32px", fontFamily: FONT, color: INK, boxShadow: "0 -6px 30px rgba(20,16,70,.14)" }}>
      <div style={{ fontSize: 33, fontWeight: 700, display: "flex", justifyContent: "space-between" }}><span>{a.left}</span><span style={{ color: GREEN }}>{a.right}</span></div>
      <div style={{ height: 50, borderRadius: 25, background: "#CFF3DC", marginTop: 14, position: "relative", overflow: "hidden" }}><div style={{ width: `${a.pct * q}%`, height: "100%", background: ORANGE, borderRadius: 25 }} /></div>
      <div style={{ fontSize: 27, opacity: 0.65, marginTop: 8 }}>Example</div>
    </div>
  );
};

// ---------- a readable resume ----------
const LH = 76, HH = 88;
const fit = (t: string) => Math.min(43, 870 / (t.length * 0.535));
const Resume: React.FC<P> = ({ p, ms }) => {
  const d = p.data; const ys: Record<string, number> = {}; let y = 176;
  const rows: any[] = [];
  (d.sections || []).forEach((s: any, i: number) => {
    ys[`h${i}`] = y; rows.push({ id: `h${i}`, y, h: s.h }); y += HH;
    s.lines.forEach((l: string, j: number) => { ys[`${i}.${j}`] = y; rows.push({ id: `${i}.${j}`, y, t: l }); y += LH; });
    y += 14;
  });
  const H = Math.max(y + 24, 900);
  const cams = p.acts.filter((a) => a.id !== undefined && ms >= a.at);
  const cur = last(cams), prev = cams[cams.length - 2];
  const full = 1130 / H; const zf = Math.min(1, full);
  const tgt = (a?: Act) => (a && a.id !== "all" ? { s: 1.08, y: ys[a.id] ?? 60 } : { s: zf, y: H / 2 });
  const A = tgt(prev), B = tgt(cur), q = cur ? interpolate(ms, [cur.at, cur.at + 480], [0, 1], { ...clamp, easing: (t) => t * t * (3 - 2 * t) }) : 1;
  const s = A.s + (B.s - A.s) * q + 0.006 * Math.sin(ms / 420), cy = A.y + (B.y - A.y) * q;
  const top = Math.min(0, Math.max(1130 - H * s, 1130 / 2 - cy * s));
  const act = (k: string, id: string) => p.acts.find((a) => a.k === k && a.id === id && ms >= a.at);
  const scan = last(on(p, ms, "scan")), kw = last(on(p, ms, "found")), words: string[] = d.keywords || [];
  const hi = (t: string, q2: number) => {
    if (!kw || !words.length) return t;
    const re = new RegExp(`(${words.map((w) => w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).join("|")})`, "gi");
    return t.split(re).map((x, i) => (words.some((w) => w.toLowerCase() === x.toLowerCase()) ? <mark key={i} style={{ background: `rgba(22,163,74,${0.32 * q2})`, color: "inherit", borderRadius: 8 }}>{x}</mark> : x));
  };
  return (
    <div style={{ position: "absolute", inset: 0, overflow: "hidden", borderRadius: 30, background: "rgba(255,255,255,.06)" }}>
      <div style={{ position: "absolute", left: 0, top, width: 960, height: H, transform: `scale(${s})`, transformOrigin: "50% 0", background: WHITE, borderRadius: 20, fontFamily: FONT, color: INK, boxShadow: "0 24px 70px rgba(0,0,0,.4)" }}>
        <div style={{ position: "absolute", left: 50, right: 50, top: 30 }}>
          <div style={{ fontSize: 56, fontWeight: 700, lineHeight: 1.1 }}>{d.name}</div>
          <div style={{ fontSize: 33, color: "#5b57a0", fontWeight: 600 }}>{d.title}</div>
          <div style={{ fontSize: 25, color: "#8885b5" }}>{d.contact || "Pune · name@email.com · linkedin.com/in/name"}</div>
        </div>
        {rows.map((r) => {
          if (r.h) return <div key={r.id} style={{ position: "absolute", left: 50, right: 50, top: r.y, height: HH - 10, borderBottom: `4px solid ${INDIGO}`, fontSize: 42, fontWeight: 700, color: INDIGO, lineHeight: "74px" }}>{r.h}</div>;
          const k = act("strike", r.id), f = act("fix", r.id), g = act("glow", r.id), n = act("new", r.id);
          const q1 = k ? fade(ms, k.at, 380) : 0, q2 = f ? pop(ms, f.at) : 0;
          if (p.acts.some((a) => a.k === "new" && a.id === r.id) && !n) return null;
          return (
            <div key={r.id} style={{ position: "absolute", left: 38, right: 38, top: r.y, height: LH, padding: "0 12px", lineHeight: `${LH}px`, fontSize: fit(f ? f.text : r.t), whiteSpace: "nowrap", borderRadius: 12, background: f ? `rgba(22,163,74,${0.16 * q2})` : g ? `rgba(242,140,40,${0.3 * fade(ms, g.at)})` : n ? `rgba(22,163,74,${0.16 * pop(ms, n.at)})` : k ? `rgba(225,29,72,${0.1 * q1})` : "transparent" }}>
              <span style={{ display: "inline-block", fontWeight: f || n ? 600 : 400, transform: f ? `translateX(${(1 - q2) * 60}px)` : undefined, opacity: f ? Math.max(0.05, q2) : k ? 1 - 0.45 * q1 : 1 }}>{hi(f ? f.text : r.t, kw ? fade(ms, kw.at, 600) : 0)}</span>
              {k && !f ? <div style={{ position: "absolute", left: 6, top: LH / 2 - 4, height: 8, borderRadius: 4, background: RED, width: `${97 * q1}%`, transform: "rotate(-.6deg)" }} /> : null}
            </div>
          );
        })}
        {p.acts.filter((a) => a.k === "circle" && ms >= a.at).map((a, i) => {
          const q3 = fade(ms, a.at, 420), yy = ys[a.id] ?? 60, L = 2400;
          return <svg key={i} width={960} height={LH + 60} style={{ position: "absolute", left: 0, top: yy - 30, overflow: "visible" }}><ellipse cx={480} cy={(LH + 60) / 2} rx={455} ry={LH / 2 + 16} fill="none" stroke={RED} strokeWidth={9} strokeLinecap="round" strokeDasharray={L} strokeDashoffset={L * (1 - q3)} transform={`rotate(-1 480 ${LH / 2})`} /></svg>;
        })}
        {scan && ms < scan.at + 2600 ? <div style={{ position: "absolute", left: 0, right: 0, top: ((ms - scan.at) / 2600) * H, height: 14, background: ORANGE, boxShadow: `0 0 60px 26px rgba(242,140,40,.45)` }} /> : null}
      </div>
      {last(on(p, ms, "robot")) ? <Robot p={p} ms={ms} /> : null}
      {kw ? <Match a={kw} ms={ms} /> : null}
    </div>
  );
};
const Match: React.FC<{ a: Act; ms: number }> = ({ a, ms }) => {
  const q = fade(ms, a.at, 1100), n = Math.round((a.from || 0) + (a.n - (a.from || 0)) * q), good = n / a.of >= 0.6;
  return (
    <div style={{ position: "absolute", left: 24, right: 24, bottom: 24, background: INK, borderRadius: 30, padding: "18px 34px", display: "flex", alignItems: "center", justifyContent: "space-between", fontFamily: FONT, color: WHITE, transform: `translateY(${(1 - pop(ms, a.at)) * 200}px)` }}>
      <span style={{ fontSize: 41, fontWeight: 600, lineHeight: 1.15 }}>Job keywords<br />found</span><span style={{ fontSize: 100, fontWeight: 700, color: good ? "#4ade80" : "#fb7185" }}>{n}<span style={{ fontSize: 54, color: LAV }}>/{a.of}</span></span>
    </div>
  );
};
const Robot: React.FC<P> = ({ p, ms }) => {   // what the software gets out of a two-column page
  const a = last(on(p, ms, "robot")), txt: string = a.text, n = Math.floor(interpolate(ms, [a.at, a.at + (a.dur || 3200)], [0, txt.length], clamp));
  return (
    <div style={{ position: "absolute", left: 24, right: 24, bottom: 24, top: 420, background: "#0b0a26", border: `5px solid ${ORANGE}`, borderRadius: 30, padding: 38, fontFamily: "monospace", fontWeight: 700, color: "#86efac", fontSize: 45, lineHeight: 1.42, transform: `translateY(${(1 - pop(ms, a.at)) * 800}px)`, whiteSpace: "pre-wrap" }}>
      <div style={{ color: ORANGE, fontSize: 32, marginBottom: 14 }}>WHAT THE SOFTWARE READ</div>{txt.slice(0, n)}<span style={{ opacity: Math.floor(ms / 260) % 2 }}>█</span>
    </div>
  );
};
const TwoCol: React.FC<P> = ({ p, ms }) => {
  const d = p.data, scan = last(on(p, ms, "scan"));
  return (
    <div style={{ position: "absolute", inset: 0, overflow: "hidden", borderRadius: 26, background: WHITE, fontFamily: FONT, color: INK, transform: `scale(${1 + 0.008 * Math.sin(ms / 420)})` }}>
      <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: 350, background: INDIGO, color: WHITE, padding: "44px 32px" }}>
        <Person c={LAV} s={190} />{d.left.map((x: string, i: number) => <div key={i} style={{ fontSize: x === x.toUpperCase() ? 36 : 32, fontWeight: x === x.toUpperCase() ? 700 : 400, color: x === x.toUpperCase() ? ORANGE : WHITE, marginTop: x === x.toUpperCase() ? 34 : 12 }}>{x}</div>)}
      </div>
      <div style={{ position: "absolute", left: 390, right: 30, top: 44 }}>
        <div style={{ fontSize: 58, fontWeight: 700 }}>{d.name}</div><div style={{ fontSize: 34, color: "#5b57a0", fontWeight: 600 }}>{d.title}</div>
        {d.right.map((x: string, i: number) => <div key={i} style={{ fontSize: x === x.toUpperCase() ? 38 : 33, fontWeight: x === x.toUpperCase() ? 700 : 400, color: x === x.toUpperCase() ? INDIGO : INK, marginTop: x === x.toUpperCase() ? 36 : 14, lineHeight: 1.25 }}>{x}</div>)}
      </div>
      {scan && ms < scan.at + 2400 ? <div style={{ position: "absolute", left: 0, right: 0, top: `${((ms - scan.at) / 2400) * 100}%`, height: 14, background: ORANGE, boxShadow: "0 0 60px 26px rgba(242,140,40,.5)" }} /> : null}
      {last(on(p, ms, "robot")) ? <Robot p={p} ms={ms} /> : null}
    </div>
  );
};

// ---------- A or B ----------
const AB: React.FC<P> = ({ p, ms }) => {
  const d = p.data, w = last(on(p, ms, "win")), why = last(on(p, ms, "why"));
  return (
    <div style={{ position: "absolute", inset: 0, display: "flex", flexDirection: "column", gap: 34, fontFamily: FONT }}>
      <div style={{ color: WHITE, fontWeight: 700, fontSize: 62, lineHeight: 1.12, textAlign: "center" }}>{d.q}</div>
      {d.items.map((it: any, i: number) => {
        const good = w && w.n === i, bad = w && !good, q = w ? pop(ms, w.at) : 0;
        return (
          <div key={i} style={{ flex: 1, background: WHITE, borderRadius: 34, padding: "26px 40px 26px 170px", position: "relative", display: "flex", flexDirection: "column", justifyContent: "center", border: `9px solid ${good ? GREEN : bad ? RED : "transparent"}`, opacity: bad ? 1 - 0.5 * q : 1, transform: `scale(${1 + (good ? 0.035 * q : 0) + (w ? 0 : 0.012 * Math.sin(ms / 300 + i * 3))}) rotate(${w ? 0 : 0.5 * Math.sin(ms / 420 + i * 2)}deg)`, boxShadow: "0 20px 55px rgba(0,0,0,.35)" }}>
            <div style={{ position: "absolute", left: 36, top: "50%", marginTop: -52, width: 104, height: 104, borderRadius: 52, background: good ? GREEN : bad ? RED : ORANGE, color: good || bad ? WHITE : INK, display: "grid", placeItems: "center", fontWeight: 700, fontSize: 62 }}>{good ? "✓" : bad ? "✗" : "AB"[i]}</div>
            {(Array.isArray(it) ? it : [it]).map((x: string, j: number) => <div key={j} style={{ fontSize: j === 0 ? (x.length > 60 ? 46 : 58) : 46, overflowWrap: "anywhere", fontWeight: j === 0 ? 700 : 400, lineHeight: 1.2, color: INK, marginTop: j ? 8 : 0 }}>{x}</div>)}
          </div>
        );
      })}
      <div style={{ height: 170, display: "grid", placeItems: "center" }}>{why ? <div style={{ transform: `scale(${0.7 + 0.3 * pop(ms, why.at)})`, background: ORANGE, color: INK, borderRadius: 26, padding: "18px 36px", fontWeight: 700, fontSize: 44, lineHeight: 1.18, textAlign: "center" }}>{why.text}</div> : null}</div>
    </div>
  );
};

// ---------- the recruiter's screen ----------
const Filter: React.FC<P> = ({ p, ms }) => {
  const d = p.data, fs = on(p, ms, "filter"), f = last(fs), before = fs.length > 1 ? fs[fs.length - 2].left : d.total;
  const q = f ? fade(ms, f.at, 900) : 1, n = f ? Math.round(before + (f.left - before) * q) : d.total;
  const rows: any[] = d.rows;
  const typed = f ? f.text.slice(0, Math.floor(interpolate(ms, [f.at, f.at + 450], [0, f.text.length], clamp))) : "";
  let y = 0;
  return (
    <div style={{ position: "absolute", inset: 0, background: "#F4F3FC", borderRadius: 34, overflow: "hidden", fontFamily: FONT, color: INK, boxShadow: "0 30px 80px rgba(0,0,0,.45)" }}>
      <div style={{ background: INDIGO, color: WHITE, padding: "26px 36px", display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <div><div style={{ fontSize: 40, fontWeight: 700 }}>{d.role}</div><div style={{ fontSize: 28, opacity: 0.8 }}>Applicants (example)</div></div>
        <div style={{ fontSize: 118, fontWeight: 700, lineHeight: 1, color: n < 20 ? ORANGE : WHITE, transform: `scale(${f ? 1 + 0.12 * Math.max(0, 1 - (ms - f.at) / 900) : 1})` }}>{n}</div>
      </div>
      <div style={{ margin: "26px 30px 10px", background: WHITE, borderRadius: 22, border: `5px solid ${f ? ORANGE : "#d5d2f3"}`, padding: "18px 28px", fontSize: 44, fontWeight: 600, color: f ? INK : "#9a97c9" }}>{f ? `Filter: ${typed}` : "Search skills…"}<span style={{ opacity: Math.floor(ms / 280) % 2 }}>|</span></div>
      <div style={{ position: "relative" }}>
        {rows.map((r, i) => {
          const gone = fs.find((_, j) => r.out === j + 1), g = gone ? fade(ms, gone.at + 420 + i * 45, 420) : 0, yy = y; y += 156 * (1 - g);
          return (
            <div key={i} style={{ position: "absolute", left: 30, right: 30, top: 12 + yy, height: 140, background: r.you ? "#FFF1DF" : WHITE, border: `4px solid ${r.you ? ORANGE : "transparent"}`, borderRadius: 24, display: "flex", alignItems: "center", gap: 24, padding: "0 26px", opacity: 1 - g, transform: `translateX(${g * 900}px)` }}>
              <Person c={r.you ? ORANGE : LAV} s={70} /><div style={{ flex: 1 }}><div style={{ fontSize: 47, fontWeight: 700, lineHeight: 1.15 }}>{r.name}</div><div style={{ fontSize: 34, color: "#6f6ca8" }}>{r.skills}</div></div>
            </div>
          );
        })}
      </div>
    </div>
  );
};

// ---------- offer letter ----------
const inr = (n: number) => "₹" + Math.round(n).toLocaleString("en-IN");
const Offer: React.FC<P> = ({ p, ms }) => {
  const d = p.data, cuts = on(p, ms, "cut"), tot = last(on(p, ms, "total"));
  let v = d.total; let prev = v; cuts.forEach((c) => { prev = v; v -= d.rows[c.i][1]; });
  const lc = last(cuts), show = lc ? prev + (v - prev) * fade(ms, lc.at, 700) : v;
  return (
    <div style={{ position: "absolute", inset: 0, background: WHITE, borderRadius: 30, fontFamily: FONT, color: INK, padding: 46, boxShadow: "0 30px 80px rgba(0,0,0,.45)", transform: `scale(${1 + 0.007 * Math.sin(ms / 430)})` }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline" }}><span style={{ fontSize: 50, fontWeight: 700, color: INDIGO }}>{d.title || "Offer letter"}</span><span style={{ fontSize: 30, color: "#8885b5" }}>example</span></div>
      <div style={{ textAlign: "center", margin: "20px 0 22px", background: tot ? "#DCFCE7" : LAV, borderRadius: 28, padding: "16px 0" }}>
        <div style={{ fontSize: 34, fontWeight: 600 }}>{tot ? tot.label : d.label}</div>
        <div style={{ fontSize: 118, fontWeight: 700, lineHeight: 1.08, color: tot ? GREEN : INDIGO }}>{inr(tot ? show + (tot.value - show) * fade(ms, tot.at, 800) : show)}</div>
      </div>
      {d.rows.map((r: any, i: number) => {
        const c = cuts.find((x) => x.i === i), q = c ? fade(ms, c.at, 350) : 0;
        return (
          <div key={i} style={{ position: "relative", display: "flex", justifyContent: "space-between", alignItems: "center", fontSize: 52, fontWeight: 600, padding: "32px 20px", borderBottom: "3px solid #ecebfa", background: c ? `rgba(225,29,72,${0.1 * q})` : "transparent", borderRadius: 14 }}>
            <span>{r[0]}</span><span style={{ color: c ? RED : INK }}>{c ? "− " : ""}{inr(r[1])}</span>
            {c ? <div style={{ position: "absolute", left: 14, top: "50%", height: 7, background: RED, borderRadius: 4, width: `${96 * q}%` }} /> : null}
          </div>
        );
      })}
    </div>
  );
};

// ---------- job hunt counter ----------
const Count: React.FC<P> = ({ p, ms }) => {
  const d = p.data, a = last(on(p, ms, "day")), all = on(p, ms, "day"), b = all[all.length - 2];
  const q = a && a.at > 0 ? fade(ms, a.at, 900) : 1, num = (k: string) => Math.round(((b?.[k] ?? 0) as number) + ((a?.[k] ?? 0) - (b?.[k] ?? 0)) * q);
  const fx = on(p, ms, "change");
  return (
    <div style={{ position: "absolute", inset: 0, fontFamily: FONT, color: WHITE }}>
      <div style={{ textAlign: "center", fontWeight: 700, fontSize: 54, opacity: 0.9 }}>{d.unit || "Day"}</div>
      <div style={{ textAlign: "center", fontWeight: 700, fontSize: 320, lineHeight: 0.95, color: ORANGE, transform: `scale(${1 + 0.02 * Math.sin(ms / 200)})` }}>{num("n")}</div>
      <div style={{ display: "flex", gap: 26, marginTop: 34 }}>
        {d.cols.map(([k, l]: [string, string], i: number) => (
          <div key={k} style={{ flex: 1, background: WHITE, color: INK, borderRadius: 32, padding: "26px 10px", textAlign: "center", transform: `translateY(${7 * Math.sin(ms / 330 + i)}px)` }}>
            <div style={{ fontSize: 118, fontWeight: 700, lineHeight: 1, color: i === d.cols.length - 1 ? (num(k) > 0 ? GREEN : RED) : INDIGO }}>{num(k)}</div><div style={{ fontSize: 34, fontWeight: 600, marginTop: 8 }}>{l}</div>
          </div>))}
      </div>
      <div style={{ marginTop: 40, display: "flex", flexDirection: "column", gap: 20 }}>
        {fx.map((c, i) => <div key={i} style={{ background: c.good === false ? "#FDE4EA" : "#DCFCE7", color: c.good === false ? RED : "#14532d", borderRadius: 26, padding: "22px 34px", fontSize: 54, fontWeight: 700, lineHeight: 1.2, transform: `translateX(${(1 - pop(ms, c.at)) * 700}px)` }}>{c.good === false ? "✗ " : "✓ "}{c.text}</div>)}
      </div>
    </div>
  );
};

// ---------- rapid fire: four resume tops ----------
const Rapid: React.FC<P> = ({ p, ms }) => {
  const c = last(on(p, ms, "card")), v = last(on(p, ms, "verdict")), item = p.data.cards[c ? c.i : 0], at = c ? c.at : 0;
  const judged = v && v.at > at ? v : null, q = pop(ms, at), left = p.acts.filter((a) => a.k === "verdict" && ms >= a.at);
  return (
    <div style={{ position: "absolute", inset: 0, fontFamily: FONT }}>
      <div style={{ display: "flex", gap: 20, marginBottom: 40 }}>{p.data.cards.map((_: any, i: number) => <div key={i} style={{ flex: 1, height: 74, borderRadius: 22, display: "grid", placeItems: "center", fontSize: 44, fontWeight: 700, color: WHITE, background: left[i] ? (left[i].ok ? GREEN : RED) : i === (c ? c.i : 0) ? ORANGE : "rgba(255,255,255,.16)" }}>{left[i] ? (left[i].ok ? "✓" : "✗") : i + 1}</div>)}</div>
      <div style={{ background: WHITE, color: INK, borderRadius: 34, padding: "50px 48px", minHeight: 780, display: "flex", flexDirection: "column", justifyContent: "center", transform: `translateX(${(1 - q) * 800}px) rotate(${(1 - q) * 6 + 0.4 * Math.sin(ms / 400)}deg)`, border: `10px solid ${judged ? (judged.ok ? GREEN : RED) : "transparent"}`, boxShadow: "0 26px 70px rgba(0,0,0,.42)" }}>
        {item.map((x: string, j: number) => <div key={j} style={{ fontSize: j === 0 ? 84 : 60, overflowWrap: "anywhere", fontWeight: j === 0 ? 700 : j === 1 ? 600 : 400, lineHeight: 1.28, color: j === 1 ? "#5b57a0" : INK, marginTop: j ? 18 : 0 }}>{x}</div>)}
      </div>
      {judged ? <div style={{ marginTop: 34, textAlign: "center", transform: `scale(${0.6 + 0.4 * pop(ms, judged.at)})` }}><span style={{ background: judged.ok ? GREEN : RED, color: WHITE, borderRadius: 26, padding: "18px 38px", fontSize: 48, fontWeight: 700, display: "inline-block", lineHeight: 1.2 }}>{judged.why}</span></div> : null}
    </div>
  );
};

const STAGES: Record<string, React.FC<P>> = { chat: Chat, resume: Resume, twocol: TwoCol, ab: AB, filter: Filter, offer: Offer, count: Count, rapid: Rapid };
const Scene: React.FC<P> = ({ p, ms }) => {
  const S = STAGES[p.design];
  return (
    <AbsoluteFill>
      <Bg ms={ms} /><Top tag={p.tag} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 236, height: 1150 }}><S p={p} ms={ms} /></div>
      <Countdown p={p} ms={ms} /><Stamp p={p} ms={ms} top={p.design === "chat" ? 400 : 300} /><Big p={p} ms={ms} />
    </AbsoluteFill>
  );
};
export const Studio: React.FC<StudioProps> = (p) => {
  const f = useCurrentFrame(), { fps } = useVideoConfig(), ms = (f / fps) * 1000;
  const [h] = useState(() => delayRender("fonts"));
  useEffect(() => { document.fonts.ready.then(() => continueRender(h)); }, [h]);
  const k = interpolate(ms, [p.durationMs - 320, p.durationMs - 34], [0, 1], clamp);
  return (
    <AbsoluteFill>
      <Scene p={p} ms={ms} /><Subs p={p} ms={ms} />
      {k > 0 ? <AbsoluteFill style={{ opacity: k }}><Scene p={p} ms={0} /></AbsoluteFill> : null}
      {p.audio ? <Audio src={staticFile(p.audio)} /> : null}
    </AbsoluteFill>
  );
};
