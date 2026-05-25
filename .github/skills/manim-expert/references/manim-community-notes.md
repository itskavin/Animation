# Manim Community Notes

## What Manim This Skill Targets
- Manim Community Edition, not the older incompatible 3Blue1Brown implementation.
- The installation and reference material should come from the official Manim Community docs when possible.

## Common Building Blocks
- `Scene`, `MovingCameraScene`, and `ThreeDScene` are the main scene types.
- `Mobject`, `VGroup`, `MathTex`, `Text`, `ImageMobject`, `Axes`, `Dot`, `Circle`, `Square`, and `ValueTracker` are common primitives.
- `always_redraw` and updaters are useful when objects should track changing state.

## Common Animation Patterns
- `Create`, `Write`, `FadeIn`, `FadeOut`, `Transform`, `ReplacementTransform`, `Indicate`, `MoveAlongPath`, `LaggedStart`, `Succession`, and `AnimationGroup` cover most scene beats.
- `self.add(...)` places objects immediately, while `self.play(...)` animates them.
- `self.wait(...)` is the standard way to control pacing.

## Rendering Reminders
- A typical quick render command is `manim -pql file.py SceneName`.
- `-p` previews the result after rendering.
- `-ql` is a fast, low-quality render suitable for iteration.
- Use higher quality only after the motion is correct.

## Practical Checks
- Verify imports before debugging animation logic.
- Check the file path, scene class name, and media output path when a render fails.
- Confirm any API uncertainty against the installed package or official docs before changing code.