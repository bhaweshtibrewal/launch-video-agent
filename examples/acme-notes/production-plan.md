# Production plan: Acme Notes (Remotion)

Path A from `references/production-pipelines.md`. Starting point: `remotion-starter/` at the repo root.

1. Copy `remotion-starter/` to a new folder and run `npm install` there.
2. Copy `examples/acme-notes/beat-sheet.json` over `remotion-starter/src/beat-sheet.json`.
3. Run `npm run studio`. The `LaunchFilm` composition reads width, height, fps and beats from the JSON and shows
   every beat as kinetic type with the motion defaults (8 to 12 frame moves, default ease, 1.08 overshoot).
4. Check the rough cut against the beat sheet: one beat per row, times match, every line readable.
5. Replace text-only beats with real scenes, one component per beat:
   - Beat 1: memo list as PNG layers from Figma, rows pulsing with a 3-frame stagger.
   - Beat 2 and 4: an SVG waveform whose bar heights come from a seeded random function, so renders repeat.
   - Beat 3: interpolate the dot's scale to 0, then the logo with a spring (high stiffness, moderate damping).
   - Beat 5: a note card; bullets typed with one character per frame.
   - Beat 6: three chips on bezier paths into the week view, 3 frames apart.
   - Beat 7: `<OffthreadVideo>` of `memo-to-note.mov`, `playbackRate` 8, a "8x" label in the corner.
   - Beat 8: logo pop, then the URL fading up over 8 frames.
6. Add audio: the music bed on one `<Audio>` track, each effect as its own `<Audio>` inside a `<Sequence>` that starts
   on its frame. Duck the music 3 dB under the proof beat.
7. Render the master: `npx remotion render LaunchFilm out/acme-notes-20s.mp4`.
8. Render the 16:9 hero loop from the same scenes by passing `--props` with width 1920 and height 1080 and a
   landscape layout switch. Drop beats 1 and 2 so it loops from the logo.
9. Render the 6 s teaser: beats 4, 5 and 8 only, using a second beat-sheet file.
10. Commit the project. The five repost variants are new JSON files, not new edits.

Export: H.264, 1080 x 1920, 30 fps, about 12 Mbps, AAC 320 kbps, loudness about -14 LUFS.
