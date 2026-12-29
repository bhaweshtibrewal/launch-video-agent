import { Easing } from "remotion";

// Motion defaults from skills/launch-video-agent/references/motion-design.md (30 fps).
export const MOVE_FRAMES = 10; // a move: 8 to 12 frames
export const SLAM_FRAMES = 8;
export const EXIT_FRAMES = 8;
export const STAGGER_FRAMES = 3; // word by word, 3 frames apart
export const FRAMES_PER_CHAR = 1.5; // typing: 1 to 2 frames per character
export const SUB_DELAY_FRAMES = 12; // sub line follows the headline
export const OVERSHOOT = 1.08; // pop-ins: 0 to 1.08 to 1, peak at 60% of the move
export const HOLD_DRIFT = 0.01; // 1% scale drift during holds so nothing is frozen

export const EASE = Easing.bezier(0.16, 1, 0.3, 1); // entrances
export const EXIT = Easing.bezier(0.7, 0, 0.84, 0); // exits
export const STAY = Easing.bezier(0.65, 0, 0.35, 1); // moves that stay on screen

// Safe zones for 1080 x 1920 (camera-and-framing.md).
export const SAFE = { top: 220, bottom: 380, right: 120, left: 60 };
