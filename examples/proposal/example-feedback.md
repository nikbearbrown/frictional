# Proposal feedback: step-free campus route

Synthetic example based on the timestamped outline in [campus-route.json](campus-route.json). No video was viewed. The changes below are suggestions, not claims made by the student.

## What I understood

You want campus visitors to find a step-free route between two buildings (0:21). The first demo would compare two routes on a small synthetic map (0:49).

## What to keep

Keep the two-building scope. The small map makes it possible to explain why the route changes without spending the project building a campus GIS.

## Changes before building

1. At 0:49 you describe the demo, but the outline does not say what would make a route unacceptable. Draw a small graph where the shortest route has stairs and a longer route is step-free. Mark the route you expect and why before writing code.
2. The portfolio plan at 1:12 includes a demo and rationale. Add what your data can and cannot establish. A synthetic map demonstrates the routing rule; it cannot establish that a real path is accessible or currently open.

## Minimum convincing demo

Give the same start and destination to a shortest-path baseline and your step-free route finder. On the hand-checked map, the baseline should select the shorter path with stairs; the step-free version should select the longer path. In a second case, close the only step-free edge. If the program still suggests a route, the check fails. Do not deploy this as actual navigation on the synthetic evidence.

## What to capture for the portfolio

Keep the annotated graph, the expected routes, and both observed outcomes. Explain why you modeled blocked access the way you did and what AI helped with, if applicable. Include one missing real-world input, such as reliable information on temporary closures, and who would need to verify it before deployment.

**Next deliverable:** an annotated diagram with two routes, one closure, and the expected output in each case.
