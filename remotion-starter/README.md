# Remotion starter

A minimal Remotion project that turns a beat sheet (JSON) into a rough cut: every beat becomes kinetic type with
the skill's motion defaults (10-frame moves, the default ease, 1.08 overshoot, word stagger of 3 frames, typing at
1.5 frames per character, 1% hold drift, safe zones for 1080 x 1920).

Use it to check timing and words before you build real scenes. Then swap beats for real components one by one.

## Run

```bash
npm install
npm run studio        # preview
npm run render        # writes out/launch-film.mp4
```

## Your own beat sheet

Replace `src/beat-sheet.json`, or pass another file at render time:

```bash
npx remotion render LaunchFilm out/teaser.mp4 --props=./my-teaser.json
```

The props file wraps the sheet: `{ "sheet": { ...same fields as src/beat-sheet.json... } }`.

Beat fields: `id`, `start` and `end` in seconds, `purpose`, `style` (`slam`, `word`, `type` or `logo`), `text`
and an optional `sub` line. Sheet fields: `width`, `height`, `fps`, `palette` (`background`, `text`, `accent`),
`font` and `beats`. The composition takes its size, fps and length from the sheet.

## Files

```text
src/index.ts         registers the root
src/Root.tsx         the LaunchFilm composition, sized from the beat sheet
src/LaunchFilm.tsx   one Sequence per beat, four text styles
src/motion.ts        timing, easing and safe-zone defaults
src/types.ts         beat sheet types
src/beat-sheet.json  the fictional example from examples/acme-notes/
```

Versions are pinned in `package.json`; every `remotion` and `@remotion/*` package must share one exact version.

No lockfile is shipped, so packages below the pinned direct versions can drift. Run `npm install` once and commit
the `package-lock.json` it writes in your own copy if you need repeatable builds.

## Remotion licence

Remotion is not covered by this repo's licence. It has its own licence, which is free for some users and needs a
paid company licence for others. Check https://www.remotion.dev/license before you use it at work.
