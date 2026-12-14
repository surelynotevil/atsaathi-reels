import React from "react";
import { Composition } from "remotion";
import { Reel, ReelProps } from "./Reel";

const demo: ReelProps = {
  id: "demo", design: "scan", durationMs: 9000, audio: "", hook: "Your resume got|rejected by a robot",
  lines: [
    { text: "Your resume got rejected by a robot.", startMs: 100, endMs: 1900 },
    { text: "Here is a data analyst resume.", beat: "found", startMs: 2100, endMs: 4000 },
    { text: "Missing keywords.", beat: "missing", startMs: 4100, endMs: 5600 },
    { text: "Add them.", beat: "score", startMs: 5700, endMs: 7000 },
    { text: "Check yours free.", beat: "cta", startMs: 7200, endMs: 8800 },
  ],
  pages: [], data: { role: "Data analyst", found: ["Excel", "SQL"], missing: ["Power BI", "Python"], scoreFrom: 48, scoreTo: 86 },
};

export const Root: React.FC = () => (
  <Composition id="Reel" component={Reel} width={1080} height={1920} fps={30} durationInFrames={270} defaultProps={demo}
    calculateMetadata={({ props }) => ({ durationInFrames: Math.ceil((props.durationMs / 1000) * 30) })} />
);
