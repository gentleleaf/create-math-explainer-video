---
name: create-math-explainer-video
description: Create polished Chinese visual explainer videos for mathematics problems, including algebra, functions, calculus, sequences, probability, plane geometry, analytic geometry, vectors, and statistics. Use when the user asks to turn a math problem, solution image, textbook exercise, or worked solution into an MP4/video lesson, animated solution, graph-based explanation, or reusable math-video workflow.
---

# Create Math Explainer Video

Produce a mathematically correct, visually restrained 1280×720 lesson video with Chinese narration, LaTeX mathematics, diagrams, and synchronized animation.

## Workflow

1. Read the problem and independently solve it. Treat a supplied solution as a reference, not as a complete derivation. Correct errors and explicitly restore every omitted substitution, expansion, factorization, cancellation, sign change, case condition, and theorem premise needed by the intended audience.
2. Build a step ledger before storyboarding: give every visible inference an input, operation/reason, and output. Do not allow an unexplained algebraic jump merely because the source answer skips it.
3. Write narration as atomic claims. One segment should explain one inference, construction, calculation, or conclusion. Give the viewer enough hold time to read the visible line before introducing the next one.
4. Select scene patterns from [references/scene-patterns.md](references/scene-patterns.md). Read only the sections relevant to the problem type.
5. Create a storyboard with segment narration, on-screen content units, visual action, color role, expected duration, and each formula's persistent destination on the derivation board.
6. Enforce [references/visual-spec.md](references/visual-spec.md) before rendering.
7. Render every variable, number, coordinate, operator, interval, equation, and mathematical symbol with LaTeX. Render Chinese prose in Songti. For mixed sentences, compose Chinese spans and inline LaTeX on one baseline.
8. Generate formula assets with `scripts/render_latex.cjs`. Generate narration and exact segment timings with `scripts/make_narration.py`.
9. Copy `assets/video_template.py` into the working directory and implement only the problem-specific `frame(t)` and diagram functions.
10. Render H.264 video at 1280×720, 24 fps; mux 48 kHz AAC narration.
11. Extract representative frames from every scene and inspect them. Fix collisions, ambiguous graphics, clipping, inconsistent type, missing intermediate steps, and excessive density before delivery.

## Proof-depth calibration

- Keep the logical chain complete, but do not turn every routine or visually evident fact into a separate formal proof. Logical closure is required; exhaustive proof is not.
- Match the depth to the task. For multiple-choice and fill-in questions, state the theorem, condition, or equality case needed for the conclusion, and show it clearly in the diagram. Do not add a coordinate, existence, or intersection calculation when attainability is evident from the standard configuration and is not the point being tested.
- Formally verify feasibility, equality attainment, branch/domain membership, or existence only when it is genuinely doubtful, can fail under the stated constraints, affects the answer, or the question explicitly asks for proof.
- Restore omitted algebra on the essential solution path. Do not expand an optional auxiliary verification into a long detour that is harder than the tested idea.
- Prefer the shortest rigorous explanation appropriate to the audience: one visible condition plus a faithful diagram may close the logic better than an extra page of symbolic calculation.

## Non-negotiable typography

- Use one global content size: 30 px at 1280×720.
- Use Songti Regular for Chinese prose.
- Use LaTeX for all mathematical content, including isolated `x`, `2`, `-4`, point names, tick labels, inequalities, and inline expressions.
- Keep the same LaTeX source font size for every asset. Fractions and radicals may become naturally taller; never scale them independently.
- Do not shrink content to fit. Paginate at a logical reasoning boundary.
- Treat a graph or geometry diagram as two content units. A page may contain at most three units total.
- Treat branding/watermarks as UI, not content; keep them unobtrusive.

## Layout and pagination

- Keep a 72 px safe margin and at least 48 px between unrelated content blocks.
- Prefer one visual center per page.
- Use either a centered derivation layout or a diagram-left/explanation-right layout.
- Split a page when it contains more than three content units, when two formulas would be closer than 48 px, or when a formula would cross the safe area at the global size.
- Split long derivations at implication, substitution, case change, theorem application, or conclusion boundaries.
- Never solve crowding by reducing font size.

## Persistent derivation board

- Default to cumulative blackboard behavior for multi-step algebra: write the active formula in the visual center, then animate it to a reserved upper-left or previous-step slot before revealing the next formula.
- Preserve earlier equations on screen whenever they are inputs to the next inference. Do not hard-cut from one formula to an unrelated blank page while the same derivation is continuing.
- Assign fixed ledger slots during storyboarding. Completed lines become muted but remain fully legible; the active line uses the semantic highlight color.
- End each question with a complete derivation board containing the full mathematical chain, not only the answer. Use two columns at the global size when needed.
- For a derivation too long for one 1280×720 viewport, keep one continuous tall board and pan the camera over it; finish with a columnar recap of the essential complete chain. Never shrink the type.
- A coherent derivation ledger counts as one content unit for density testing; each line within it must still keep at least 28 px vertical clearance from adjacent formula bounding boxes.

## Animation language

- Reveal formulas and mixed lines left-to-right as if written.
- Draw graphs, loci, auxiliary lines, and geometry constructions progressively.
- Transform or recolor corresponding terms when an algebraic relationship changes.
- Introduce point labels only after the point appears.
- Shade intervals or regions between explicit boundary lines; label boundaries numerically with LaTeX.
- Use color semantically: teal for primary objects, orange for active branch/construction, magenta-red for constraints or excluded regions, dark ink for explanation.
- Avoid decorative motion, dashboard chrome, title bars, large answer boxes, and whole-page pop-ins.
- After a formula is read, allow at least 0.8 s of stable hold time before moving it or revealing the next line.
- Move completed formulas along a visible 0.5–0.9 s path into their ledger slots; never teleport them between pages.
- Treat every line, ray, chord, secant, connector, brace, and moving label as persistent scene state. Recompute its geometry from the current point positions and redraw it on every frame after introduction.
- Never animate a persistent segment by multiplying both endpoints toward the same anchor; that collapses it to zero length. Reveal it by fixing one endpoint and interpolating the other toward its final endpoint, then keep drawing the final segment.
- In Manim, prefer `always_redraw` or an updater for geometry attached to moving points. Remember that `ReplacementTransform` removes its source; explicitly add or reconstruct any object that must remain afterward, set a stable `z_index`, and test after every transform boundary.

## Narration

- Default to `zh-CN-XiaoxiaoNeural`, rate `-5%`, pitch `-2Hz` unless the user requests another voice.
- Write spoken Chinese naturally; read formulas semantically rather than character-by-character.
- Cache per-segment audio. Insert 0.6–0.8 s between segments.
- Drive scene timing from measured audio duration, not guessed timestamps.

## Diagram requirements

- Make graphs mathematically faithful within the displayed window.
- Show important points, intercepts, extrema, asymptotes, domains, and excluded regions when they support the reasoning.
- Use two horizontal/vertical boundary lines plus translucent fill for an interval or planar region; do not use an unexplained color swatch.
- In geometry, preserve incidence, parallelism, perpendicularity, tangency, and relative scale unless the scene explicitly says it is schematic.
- Put all labels in collision-free positions and render mathematical labels with LaTeX.

## Validation checklist

- Verify the final answer and every intermediate claim.
- Compare the step ledger with the source solution and confirm all source omissions were reconstructed. Every equality arrow must be justified by an adjacent visible line or narration.
- Confirm the reasoning is logically closed at the expected exam level without over-proving routine visual facts. For multiple-choice and fill-in questions, remove auxiliary verification that does not change or clarify the tested idea.
- Confirm formulas persist through a continuous derivation, move into stable ledger slots, and remain long enough to read.
- Confirm the end of each question shows the complete derivation chain at the global size.
- Confirm every mathematical character is LaTeX-rendered.
- Confirm all content uses the same base size.
- Confirm no page exceeds three units and no element enters the safe margin.
- Confirm curves and shaded regions match the stated inequalities.
- Confirm narration aligns with the visible step.
- Inspect frames during reveals as well as final scene states.
- Sample dynamic diagrams before, during, and after every point motion or transform. Confirm each persistent connector remains nonzero, visible, attached to the correct endpoints, and above the intended background layer.
- Measure rendered alpha bounding boxes on summary pages. Require at least 28 px of true edge-to-edge clearance between formula/formula and formula/text blocks; center-to-center spacing alone is not a collision test.
- Confirm the MP4 has H.264 video, AAC audio, 1280×720 resolution, and no clipped ending.

## Deliverables

Return the MP4 and the problem-specific source script. If the user has an existing website demo and asks to update it, replace the demo only after video QA, apply a cache-busting version, build, and deploy through the site's required hosting workflow.
