import React from "react";
import { Composition } from "remotion";
import { LaunchFilm, type LaunchFilmProps } from "./LaunchFilm";
import { sheetEnd, type BeatSheet } from "./types";
import sheetJson from "./beat-sheet.json";

const sheet = sheetJson as BeatSheet;

export const RemotionRoot: React.FC = () => (
  <Composition
    id="LaunchFilm"
    component={LaunchFilm}
    defaultProps={{ sheet } satisfies LaunchFilmProps}
    width={sheet.width}
    height={sheet.height}
    fps={sheet.fps}
    durationInFrames={Math.max(1, Math.round(sheetEnd(sheet) * sheet.fps))}
    // Props passed with --props (a different beat sheet) set the size, fps and length.
    calculateMetadata={({ props }) => ({
      width: props.sheet.width,
      height: props.sheet.height,
      fps: props.sheet.fps,
      durationInFrames: Math.max(1, Math.round(sheetEnd(props.sheet) * props.sheet.fps)),
    })}
  />
);
