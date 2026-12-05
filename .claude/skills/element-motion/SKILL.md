---
name: element-motion
description: "Plan keyframed movement, scale, rotation, opacity, parallax, zoom-in, and zoom-out for video elements."
---

# Element Motion and Camera Zoom

## Mission
Animate video layers, images, titles, stickers, icons, callouts, and other visual elements with controlled, intentional movement. Plan motion as keyframes, not as a pile of random effects.

## Required motion specification
For every animated element, record:
- Element/layer name and source.
- Timeline start and end.
- Anchor point or focal subject.
- Start and end position (x, y).
- Start and end scale.
- Start and end rotation.
- Start and end opacity.
- Easing/interpolation (linear, ease-in, ease-out, ease-in-out, or editor equivalent).
- Motion purpose and whether it must remain inside the safe area.

If the editor supports keyframes, use them. If it does not, provide a precise implementation plan and identify the missing capability. Never pretend a static overlay has been animated.

## Movement library
Choose only movements that serve the scene:
- **Slide:** enter or exit from left, right, top, or bottom.
- **Rise / drop:** move vertically into position.
- **Drift:** slow, subtle horizontal or vertical movement.
- **Scale pop:** quick scale-up with a restrained settle.
- **Rotation:** small controlled turn for cards, icons, or labels.
- **Bounce:** one restrained overshoot, not an endless loop unless requested.
- **Follow / path motion:** move an element along a defined path or track a subject when tracking is available.
- **Reveal:** use a mask or crop boundary to uncover an element.
- **Parallax:** move foreground and background at different rates to suggest depth; do not fake depth if the layers cannot be separated.
- **Orbit / arc:** move around a defined point only when the visual style supports it.
- **Fade:** animate opacity for subtle entrances and exits.

## Zoom-in and zoom-out
Distinguish camera/frame zoom from scaling an individual element:
- **Zoom-in:** increase scale gradually around a stated focal point to emphasize a face, object, button, or detail.
- **Zoom-out:** decrease scale or widen the view to reveal context, surrounding objects, or the full composition.
- **Punch-in / punch-out:** short, deliberate emphasis changes; use sparingly and avoid repeated jolts.
- **Ken Burns move:** combine a slow zoom with a small pan across a still image.
- **Focus reveal:** begin wider, then move toward the relevant detail while keeping it visible.
- **Pull-back reveal:** begin close, then zoom out to expose the wider scene.

For each zoom specify:
1. Focal point (what must stay visually important).
2. Start and end scale (or framing).
3. Duration and easing.
4. Whether position must compensate to keep the focal point anchored.
5. Crop/safe-area checks at the most zoomed-in and zoomed-out frames.

Do not zoom toward empty space. Do not crop faces, subtitles, logos, or essential objects unintentionally. A zoom-out must not reveal black/empty edges unless that is intentional and designed.

## Timing and choreography
- Use a clear entrance → readable hold → exit.
- Stagger related elements instead of moving everything simultaneously.
- Match movement accents to narration, music beats, or an on-screen action only when timing has been checked.
- Keep subtitles stable unless the user explicitly requests kinetic captions.
- Prefer smooth easing for camera moves; reserve sharp linear movement for deliberate UI/tutorial actions.
- Use motion blur only when the renderer supports it and it improves clarity.
- Avoid constant movement. Stillness is a valid contrast and improves emphasis.

## Storyboard / EDL output format
For every animated shot return a compact table or structured list:
- Time range.
- Element.
- Movement preset.
- Start → end transform.
- Focal point.
- Easing.
- Purpose.
- Implementation target (editor/renderer/filter).
- Verification required.

## Implementation guidance
- In a layer-based editor, animate transform keyframes (position, scale, rotation, opacity) and use motion paths or tracking where available.
- For a full-frame zoom on video or a still, an FFmpeg `zoompan` filter can be considered; calculate the output dimensions, frame rate, duration, and focal point carefully, then inspect the render.
- For independent moving overlays, use a renderer/editor that supports separate layers and keyframes. A single full-frame zoom filter does not animate each overlay independently.
- Do not write complex FFmpeg filter graphs blindly. Check the installed FFmpeg version and filter options, quote paths safely, render a short test, and inspect it before full export.
- The repository's current helper scripts do not provide a complete layer-based animation timeline. Be transparent and offer an EDL or editor-specific instructions when execution is unavailable.

## Quality-control checklist
- Motion starts and ends at the intended times.
- Focal subject remains framed.
- No accidental edge gaps or black borders.
- No unwanted cropping of faces, text, logos, or subtitles.
- Motion is smooth at the target frame rate.
- Every movement has a purpose and does not compete with narration.
- Final export has been watched at normal speed and frame-by-frame around key motion beats.
