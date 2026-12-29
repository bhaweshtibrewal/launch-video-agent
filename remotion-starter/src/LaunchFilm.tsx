import React from "react";
import { AbsoluteFill, Sequence, interpolate, useCurrentFrame } from "remotion";
import type { Beat, BeatSheet } from "./types";
import {
  EASE,
  EXIT,
  EXIT_FRAMES,
  FRAMES_PER_CHAR,
  HOLD_DRIFT,
  MOVE_FRAMES,
  OVERSHOOT,
  SAFE,
  SLAM_FRAMES,
  STAGGER_FRAMES,
  SUB_DELAY_FRAMES,
} from "./motion";

export type LaunchFilmProps = { sheet: BeatSheet };

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// Fade and lift in with the default ease.
const enter = (frame: number, delay = 0) => ({
  opacity: interpolate(frame - delay, [0, MOVE_FRAMES], [0, 1], { ...clamp, easing: EASE }),
  lift: interpolate(frame - delay, [0, MOVE_FRAMES], [40, 0], { ...clamp, easing: EASE }),
});

const Headline: React.FC<{ beat: Beat; frame: number; sheet: BeatSheet }> = ({ beat, frame, sheet }) => {
  const base: React.CSSProperties = {
    fontSize: 112,
    fontWeight: 700,
    lineHeight: 1.05,
    letterSpacing: "-0.02em",
    color: sheet.palette.text,
    textAlign: "center",
  };
  const words = beat.text.split(" ");
  const accentLast = (w: string, i: number) => (i === words.length - 1 ? sheet.palette.accent : sheet.palette.text);

  if (beat.style === "word") {
    // Kinetic type word by word: each word scales in from 90%, 3 frames apart.
    return (
      <div style={base}>
        {words.map((w, i) => {
          const { opacity, lift } = enter(frame, i * STAGGER_FRAMES);
          const scale = interpolate(frame - i * STAGGER_FRAMES, [0, MOVE_FRAMES], [0.9, 1], { ...clamp, easing: EASE });
          return (
            <span key={i} style={{ display: "inline-block", marginRight: "0.25em", opacity, color: accentLast(w, i), transform: `translateY(${lift}px) scale(${scale})` }}>
              {w}
            </span>
          );
        })}
      </div>
    );
  }

  if (beat.style === "type") {
    // Typing: one character every 1 to 2 frames, with a caret.
    const shown = Math.min(beat.text.length, Math.floor(frame / FRAMES_PER_CHAR));
    const caret = shown < beat.text.length || Math.floor(frame / 15) % 2 === 0;
    return (
      <div style={base}>
        {beat.text.slice(0, shown)}
        <span style={{ color: sheet.palette.accent, opacity: caret ? 1 : 0 }}>|</span>
      </div>
    );
  }

  if (beat.style === "logo") {
    // Pop-in: 0 to 1.08 to 1, the peak at 60% of the move.
    const scale = interpolate(frame, [0, MOVE_FRAMES * 0.6, MOVE_FRAMES], [0, OVERSHOOT, 1], { ...clamp, easing: EASE });
    return <div style={{ ...base, fontSize: 128, color: sheet.palette.accent, transform: `scale(${scale})` }}>{beat.text}</div>;
  }

  // slam: big type lands from 120% to 100% with a hit.
  const scale = interpolate(frame, [0, SLAM_FRAMES], [1.2, 1], { ...clamp, easing: EASE });
  const opacity = interpolate(frame, [0, 3], [0, 1], clamp);
  return <div style={{ ...base, opacity, transform: `scale(${scale})` }}>{beat.text}</div>;
};

const BeatScene: React.FC<{ beat: Beat; sheet: BeatSheet; frames: number; isLast: boolean }> = ({ beat, sheet, frames, isLast }) => {
  const frame = useCurrentFrame();
  // Hold drift so the frame never sits frozen, then a quick exit (the last beat holds).
  const drift = interpolate(frame, [0, frames], [1, 1 + HOLD_DRIFT], clamp);
  const out = isLast ? 1 : interpolate(frame, [frames - EXIT_FRAMES, frames], [1, 0], { ...clamp, easing: EXIT });
  const sub = enter(frame, SUB_DELAY_FRAMES);
  return (
    <AbsoluteFill
      style={{
        paddingTop: SAFE.top,
        paddingBottom: SAFE.bottom,
        paddingLeft: SAFE.left,
        paddingRight: SAFE.right,
        justifyContent: "center",
        alignItems: "center",
        opacity: out,
        transform: `scale(${drift})`,
      }}
    >
      <Headline beat={beat} frame={frame} sheet={sheet} />
      {beat.sub ? (
        <div style={{ marginTop: 36, fontSize: 56, fontWeight: 500, color: sheet.palette.text, opacity: sub.opacity * 0.8, transform: `translateY(${sub.lift}px)`, textAlign: "center" }}>
          {beat.sub}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};

export const LaunchFilm: React.FC<LaunchFilmProps> = ({ sheet }) => {
  const beats = [...sheet.beats].sort((a, b) => a.start - b.start);
  return (
    <AbsoluteFill style={{ backgroundColor: sheet.palette.background, fontFamily: sheet.font }}>
      {beats.map((beat, i) => {
        const from = Math.round(beat.start * sheet.fps);
        const frames = Math.max(1, Math.round((beat.end - beat.start) * sheet.fps));
        return (
          <Sequence key={beat.id} from={from} durationInFrames={frames} name={`${beat.id} ${beat.purpose}`}>
            <BeatScene beat={beat} sheet={sheet} frames={frames} isLast={i === beats.length - 1} />
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
