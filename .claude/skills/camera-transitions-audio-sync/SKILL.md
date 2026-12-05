---
name: camera-transitions-audio-sync
description: "Plan motivated camera moves, transitions, and synchronization to verified music and dialogue cues."
---

# Camera Moves, Transitions, and Audio Sync

## Mission
Design motivated camera movement and transitions, then synchronize selected visual accents to real music, dialogue, and sound-effect cues. The goal is a coherent edit, not constant movement or effects on every cut.

## 1. Camera move vocabulary
For each shot, identify the subject, shot size, start/end framing, move direction, duration, easing, and motivation.
- **Push-in / dolly-in:** move closer to the subject to increase intimacy or emphasis.
- **Pull-out / dolly-out:** move away to reveal context or create distance.
- **Pan:** rotate horizontally to follow or reveal.
- **Tilt:** rotate vertically to reveal height or follow action.
- **Truck left/right:** move the camera laterally while maintaining orientation.
- **Pedestal up/down:** move the camera vertically.
- **Arc / orbit:** move around a subject to reveal dimension; use only when footage or 3D scene supports it.
- **Crane / jib rise or fall:** create a larger vertical reveal when the source supports it.
- **Handheld drift:** subtle controlled instability for immediacy; avoid gratuitous shake.
- **Locked-off:** keep the camera still. Use stillness as contrast and to protect readability.

Do not confuse a digital crop/scale with a physical dolly. Label the technique accurately. Do not promise a camera move that cannot be created from the available footage, layers, or 3D scene.

## 2. Transition library and selection
- **Hard cut:** default when the next shot is clear and direct.
- **Match cut:** connect similar shape, movement, composition, or idea.
- **J-cut / L-cut:** let audio lead or continue across the visual edit.
- **Dissolve / crossfade:** passage of time, memory, or soft relationship.
- **Dip to black / color:** intentional pause or section break.
- **Wipe / mask reveal:** reveal a new scene or graphic with a defined direction.
- **Push / slide:** connect motion between adjacent shots.
- **Whip pan:** fast directional blur; use only if action direction and blur can be matched.
- **Zoom transition:** connect shots through a controlled scale move; protect the focal point.
- **Flash / glitch:** brief stylistic accent for a justified impact or tech aesthetic, not a default transition.

For every transition specify:
1. From-shot and to-shot.
2. Transition type.
3. Start time and duration (frames or seconds).
4. Direction and easing.
5. Audio cue (beat, whoosh, impact, dialogue pause, or none).
6. Whether overlap is required and how much.
7. Any text/subject that must remain visible.

Use clean cuts when a transition adds no narrative or visual value. Avoid stacking multiple transitions at one edit point.

## 3. Audio cue mapping
Work from the actual supplied audio whenever available.
- Listen to the music and dialogue; inspect waveform/spectrogram or use a beat-detection feature when available.
- Record BPM and beat/bar markers only when measured or supplied. If detection is uncertain, mark cues as approximate and request a manual review.
- Build a cue sheet with timestamp, cue type, source, strength, and intended visual response.
- Cue types include downbeat, bar change, percussion hit, fill, riser, drop, silence/pause, dialogue stress, breath, and designed SFX.
- Prioritize story and speech rhythm over mechanical beat matching.
- Not every beat needs a cut. Use selected accents for transitions, title reveals, zoom punches, and motion changes.
- Never place a loud impact or dense effect over important dialogue. Duck music under speech as needed.
- Keep SFX timing frame-accurate where the editor supports it; use fades and tails deliberately.

## 4. Timing and easing
- Use frames as the final timing unit after choosing the project frame rate.
- Specify in/out frames for camera moves and transitions.
- Smooth camera moves usually use ease-in/ease-out or a gentle linear move; sharp linear movement is appropriate for intentional UI/tutorial motion.
- Let the audience register a move: avoid beginning a second major movement before the first has settled.
- Keep subtitles readable for the full required reading time. Do not hide them behind wipes, flashes, or moving overlays.
- Use brief holds after important reveals and before a new information beat.

## 5. Required deliverable: camera + transition + audio cue sheet
For each scene or edit point, output:
- Scene/edit ID and timeline range.
- Shot size and subject.
- Camera move and start → end framing.
- Element movement, if separate from camera.
- Transition type, duration, direction, easing.
- Audio cue timestamp and cue type.
- Intended visual accent.
- Dialogue/subtitle protection notes.
- Implementation target and verification status.

Example (illustrative timings only; do not treat as measured audio):
| Time | Visual action | Audio cue | Edit decision |
|---|---|---|---|
| 00:00–00:02 | Locked close-up, then subtle push-in | Hook begins | Hard cut on first frame; keep voice clear |
| 00:02–00:05 | Detail reveal with slow pan | Measured accent at 00:03.2 | Mask reveal timed to accent |
| 00:05–00:08 | Pull-out to wider context | Dialogue pause | Pull-out over pause; no impact SFX |

## 6. Implementation and honest limits
- Use the selected editor's native camera/transform keyframes and transition controls where available.
- For simple full-frame moves, FFmpeg filters may be suitable, but verify filter behavior, frame count, crop, and output dimensions with a short test render.
- A full-frame filter does not create independent camera parallax or per-layer animation.
- Automatic beat detection depends on the audio file and available analysis tools. Without the audio, produce a cue-sheet template and label all beat timings as pending.
- If no capable editor/renderer is connected, deliver an editor-ready EDL/cue sheet and precise instructions; do not claim the timeline was rendered.

## 7. Quality control
- Camera move is motivated and technically possible with source material.
- Transition duration and direction are consistent with adjacent motion.
- Selected accents align with verified audio cues.
- Dialogue remains intelligible and subtitles readable.
- No accidental black edges, jumps, unwanted crop, or excessive motion blur.
- Watch the full render and inspect each transition and sync point.
