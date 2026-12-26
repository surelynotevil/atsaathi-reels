import React from "react";
import { Composition, registerRoot } from "remotion";
import { Studio, StudioProps } from "./Studio";

const demo: StudioProps = { id: "demo", design: "chat", tag: "HR trap", durationMs: 4000, audio: "", pages: [], data: {}, acts: [{ k: "in", at: 0, text: "What's your expected CTC?" }] };
const Root: React.FC = () => (
  <Composition id="Reel" component={Studio} width={1080} height={1920} fps={30} durationInFrames={120} defaultProps={demo}
    calculateMetadata={({ props }) => ({ durationInFrames: Math.ceil((props.durationMs / 1000) * 30) })} />
);
registerRoot(Root);
