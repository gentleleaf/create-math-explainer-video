# Scene patterns by problem type

Read only the relevant sections.

## Universal opening and conclusion

Opening: state the task in one Chinese line, reveal the given expression/diagram, then state the strategy in one line. Do not show the full written solution.

Conclusion: state the requested result, reveal one LaTeX result line, then add at most one verification or endpoint note.

## Algebra and equations

1. Show the original expression.
2. Isolate substitution/factorization on a new page if it adds a new variable or case.
3. Transform corresponding terms with color continuity.
4. Show equality conditions separately from inequality consequences.
5. Verify roots or reject extraneous solutions numerically.

Recommended visual actions: term recolor, horizontal write reveal, strike/cancel only when mathematically valid, number-line verification.

## Functions and calculus

1. Establish domain before graph behavior.
2. Reveal derivative, monotonicity, or composition reasoning on derivation pages.
3. Draw the graph progressively and mark critical points only after they are derived.
4. Use horizontal/vertical boundary lines and a translucent band for ranges, constraints, or forbidden intervals.
5. Use endpoint/open-closed point styling consistently.

Recommended visual actions: curve tracing, moving point, tangent/secant, derivative sign strip, interval shading.

## Analytic geometry and vectors

1. Draw axes and known points/lines first.
2. Introduce vector, slope, distance, or line equation beside the diagram.
3. Draw auxiliary projections/normal lines only when invoked.
4. Keep coordinates and point names in LaTeX at the global size.
5. Highlight the final locus/intersection after calculation.

Recommended visual actions: point placement, vector growth, perpendicular projection, locus trace, intersection pulse.

## Plane geometry

1. Present the clean figure with givens highlighted.
2. Add one construction per page: auxiliary line, circle, extension, or midpoint.
3. Show the theorem/relation beside the figure, not over it.
4. Preserve incidences and special relations; mark equal lengths/angles with conventional symbols.
5. Animate correspondence between equal/similar triangles using stable colors.

Recommended visual actions: construction stroke, angle arc, equal-length ticks, triangle overlay, area fill.

## Sequences and discrete mathematics

1. Show the first few terms or states.
2. Animate the recurrence or invariant locally.
3. Move to symbolic derivation on a separate page.
4. Return to a compact table/diagram to verify the formula.

Recommended visual actions: term-by-term reveal, index pointer, table highlight, recurrence arrows.

## Probability and statistics

1. Define the sample space or random variable visually.
2. Use tree, table, area model, or distribution plot.
3. Highlight only the active event/path.
4. Put counting/probability formulas beside the visualization.
5. Validate that displayed regions or frequencies sum correctly.

Recommended visual actions: branch growth, cell highlighting, histogram/bar growth, shaded probability area.

## Storyboard record

For each narration segment record:

```json
{
  "narration": "spoken Chinese",
  "page": "short page purpose",
  "units": ["diagram", "annotation"],
  "visual_action": "what appears or changes",
  "latex_assets": ["asset names"],
  "color_roles": {"teal": "primary object"},
  "qa": "what must be visibly true at page end"
}
```

Split the record into subpages whenever `units` exceeds the density rule. A narration segment may drive multiple subpages.
