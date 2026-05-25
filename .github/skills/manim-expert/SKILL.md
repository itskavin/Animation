---
name: manim-expert
description: 'Use when creating, editing, debugging, or reviewing Manim Community Edition animations in Python. Specializes in scene design, mobject APIs, animation helpers, camera control, render workflow, asset sourcing, and keeping implementations aligned with current Manim docs and source.'
argument-hint: 'What Manim scene, animation, or bug should be handled?'
---

# Manim Expert

## When to Use
- Creating new Manim scenes, animations, or motion graphics in Python
- Updating existing Manim Community Edition code to use the right API for the installed version
- Debugging render errors, missing imports, layout problems, timing issues, or asset paths
- Reviewing animations for readability, pacing, composition, and correctness

## What This Skill Does
- Plans the animation structure before coding
- Identifies the relevant Manim classes, methods, and animation helpers for the current task
- Uses current Manim Community Edition docs, local source inspection, and installed-package introspection when APIs are uncertain
- Produces clean, renderable Manim code with sensible defaults and minimal noise
- Verifies that code matches the intended motion, ordering, and visual outcome

## Asset Rules
- Do not invent or hand-draw SVGs or logos.
- If the task involves a logo animation, ask for the original SVG first or locate an official downloadable SVG source.
- Do not generate generic placeholder logos for brand-specific work.
- Use only fonts the user explicitly names, or use Poppins when the user has not specified a font.

## Workspace Patterns
- Prefer a black or dark background for logo intro and morph scenes unless the user asks for a different mood.
- Use a subtle `NumberPlane` or grid when the scene needs spatial structure or a technical feel.
- For logo reveals, the recurring pattern in this workspace is `DrawBorderThenFill`, a short hold, `set_style(fill_opacity=0)`, then `Uncreate`.
- For SVG-to-SVG logo morphs, use `Transform` with a curved `path_arc` to keep the motion readable.
- For image-based logo transitions, use `FadeOut` and `FadeIn` instead of forcing a geometric morph.
- For text-led sequences, write or place the text first, then move or fade it toward the focal object.
- Keep motion centered and deliberate unless the story beat explicitly calls for camera movement.

## Preflight Check
- Before generating a new animation, search the whole workspace for existing scene files, class names, asset names, and animation themes that match the request.
- If a matching or near-matching animation already exists, update or extend that file instead of creating a duplicate.
- Treat logo reveal, logo morph, intro, and text-to-logo scenes as duplicate candidates even when the filenames differ.
- Only create a new animation file when no suitable existing scene covers the requested motion.

## Structure Rule
- Default to separate functions or separate files for distinct animation subjects or scenes.
- If the user gives multiple items like Android, iOS, and Mac without asking for a morph, keep them separate.
- Only combine multiple items into one shared morph function when the user explicitly asks for a morph animation or one continuous transformation.
- After creating multiple scene files, run each created Python scene file at least once to validate renderability.
- After each render, ensure generated MP4 output is moved to a dedicated output folder for that scene (for example, `output/<scene_or_subject>/`).

## Core References
- [Manim Community notes](./references/manim-community-notes.md)
- [Manim asset notes](./references/manim-asset-notes.md)

## Procedure
1. Inspect the existing scene, file layout, imports, and target output.
2. Confirm the project is using Manim Community Edition and resolve uncertain APIs against the installed package or official docs.
3. If a logo or brand mark is involved, stop and obtain the original SVG or an official SVG source before drafting the scene.
4. Break the request into scene beats: setup, reveal, transform, emphasis, timing, and teardown.
5. Choose the right primitives:
   - `Scene`, `MovingCameraScene`, or `ThreeDScene`
   - `Mobject`, `VGroup`, `MathTex`, `Text`, `ImageMobject`, `Axes`, `ValueTracker`, `always_redraw`
   - `Create`, `Write`, `Transform`, `ReplacementTransform`, `FadeIn`, `FadeOut`, `Indicate`, `LaggedStart`, `Succession`, `AnimationGroup`, `MoveAlongPath`, `Restore`
6. Prefer `self.add(...)` for instant placement, `self.play(...)` for visible motion, and `self.wait(...)` for pacing.
7. Use updaters only when state must stay attached to a moving object, camera, or tracker.
8. Use only user-approved fonts, or Poppins when no font has been specified.
9. Write the smallest working change that achieves the intended animation.
10. Check for common failure points:
   - missing imports
   - coordinate or scaling mistakes
   - objects referenced before creation
   - incompatible API names for the installed Manim Community Edition release
   - render paths, media folders, and file naming
11. If needed, refine pacing, alignment, and readability before finalizing.
12. Validate by rendering or by running the narrowest available check for the touched scene.

## API Handling Rules
- Do not guess at Manim APIs when the exact method name or signature matters.
- Prefer the installed Manim Community Edition docs and local introspection over memory when behavior is version-sensitive.
- Confirm uncertain behavior from current docs, local source, or introspection before editing.
- Prefer simple, explicit constructions over clever chains when readability would suffer.
- Keep animations deterministic unless the user explicitly wants randomness.

## Rendering Rules
- For quick preview renders, use commands like `manim -pql file.py SceneName`.
- Use `-p` to preview, `-ql` for low quality, and higher quality flags only when the scene is stable.
- For notebook workflows, render the smallest scene cell or example possible before scaling up.
- When a render fails, fix the smallest local cause first before changing the scene design.
- For multi-file scene creation tasks, run every created Python scene file before handoff.
- Place each rendered MP4 into a separate output folder per scene or subject.

## Quality Criteria
- The scene renders without import or runtime errors
- The animation matches the requested story beat or visual intent
- Layout is balanced, readable, and visually intentional
- Motion has a clear beginning, middle, and end
- Changes are minimal and consistent with the surrounding codebase

## Good Inputs
- A scene file plus a description of the desired animation
- A failing Manim traceback and the relevant code block
- A request to convert a concept, equation, or diagram into animation
- An SVG asset or official brand source for logo work

## Completion Check
- Code is syntactically valid
- APIs match the installed Manim Community Edition version
- Every created scene file has been rendered at least once
- Rendered MP4 files have been moved into separate output folders
- The resulting animation is ready to render or already validated