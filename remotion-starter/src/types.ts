export type BeatStyle = "slam" | "word" | "type" | "logo";

export type Beat = {
  id: number;
  start: number; // seconds
  end: number; // seconds
  purpose: string; // hook, problem, reveal, feature, proof, payoff, cta, loop
  style: BeatStyle;
  text: string;
  sub?: string;
};

export type BeatSheet = {
  title: string;
  width: number;
  height: number;
  fps: number;
  palette: { background: string; text: string; accent: string };
  font: string;
  beats: Beat[];
};

export const sheetEnd = (sheet: BeatSheet): number =>
  sheet.beats.reduce((max, b) => Math.max(max, b.end), 0);
