# Visual specification

## Canvas

- Resolution: 1280×720
- Frame rate: 24 fps
- Background: `#F9F9F5`
- Safe area: x 72–1208, y 72–648
- Minimum block gap: 48 px
- Maximum content units per page: 3

## Typography

- Base content size: 30 CSS px / video px
- Chinese: Songti SC Regular or STSong Regular
- Mathematics: KaTeX/LaTeX at one source size of 30 px
- Mixed line: Chinese HTML span + inline KaTeX spans; align on one baseline
- Device-scale rendering: render browser assets at 2× and composite at exactly 0.5×
- Do not use ordinary font glyphs for variables, digits, coordinates, operators, or intervals

Fractions and radicals are structurally taller. Their variable x-height must remain equal to ordinary inline mathematics. Never normalize formulas by bounding-box height.

## Palette

- Ink: `#2B3D40`
- Muted ink: `#687779`
- Teal: `#2D8BA7`
- Orange: `#F19700`
- Constraint: `#A83E68`
- Excluded fill: `#FAE5EA`

Use at most three semantic colors on one page. Color meaning must remain stable across the video.

## Composition

### Centered derivation

Use for algebraic transformations, theorem application, and final results. Place two or three blocks around y=220, 360, and 500.

### Diagram + explanation

Use diagram bounds approximately x=85–700, y=140–630. Place explanation in x=780–1180. Keep no more than two explanation lines beside a diagram.

### Region emphasis

Draw explicit boundary lines first, expand a translucent fill between them, redraw important axes/curves on top, then add LaTeX boundary labels and a numeric interval statement.

## Motion

- Formula/mixed line reveal: 0.8–1.8 s, left-to-right
- Curve/construction draw: 1.5–4 s depending on complexity
- Point/label entrance: 0.3–0.6 s after its parent object
- Page change: hard cut at a reasoning boundary or a 0.2–0.35 s background fade
- Avoid scale pops and simultaneous unrelated motion
- Active-to-ledger movement: 0.5–0.9 s with smooth interpolation; preserve scale and color semantics
- Stable reading hold after a completed formula: at least 0.8 s before the next formula appears
- Persistent geometry: derive endpoints from live point coordinates and redraw every frame; reveal from one fixed endpoint to the other, then hold the complete object
- Manim attachments: use `always_redraw`/updaters, restore objects removed by replacement transforms, and assign explicit `z_index` values

## Cumulative derivation board

- Reserve ledger slots before animation. Use one column at x=120–1160 or two columns at x=100–590 and x=690–1180.
- Introduce the current line near the visual center, then translate it into the next ledger slot without changing its size.
- Keep prerequisite lines visible while deriving a consequence. Muting completed lines is allowed; reducing their size is not.
- Use 72–92 px baseline spacing for ordinary equations and more for tall fractions or radicals. Enforce at least 28 px between rendered bounding boxes.
- At the end of each question, show the entire derivation chain. If it exceeds one viewport, pan a continuous tall board and then show a two-column essential-chain recap.

## Density test

Count each item as one unit, except a graph/diagram counts as two. Examples:

- diagram + two annotation lines = 4 units → split
- formula + sentence + formula = 3 units → allowed
- theorem line + long formula + equality condition + consequence = 4 units → split into two pages

If content fails the density test, paginate. Never shrink.

## QA frame selection

For every page extract:

1. a frame during the first reveal;
2. a mid-page frame with multiple objects;
3. the final frame before the page change.

Inspect baseline alignment, math x-height, label collisions, safe margins, region correctness, and visual focus.

For every moving diagram, also inspect the frame immediately before motion, at 25%, 50%, 75%, and after motion. For summary boards, measure opaque-pixel bounding boxes and enforce 28 px edge-to-edge clearance; do not infer clearance from anchor coordinates.
