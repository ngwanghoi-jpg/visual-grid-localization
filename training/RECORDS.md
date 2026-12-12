# Training records — visual grid localization

Procedure: generate.py makes images with sealed answers; MB reads with grid
method, writes readings, score.py compares. MB must not open answers.json
before writing readings. New seed = fresh set (no memorization).

## 2026-12-11 — Mesh Avatar Studio vision-check (external)
12 markers, median 3.44px, max 5.34px, PASS (median ≤4, max ≤10).
Signed errors not available from their scorer.

## 2026-12-11 — set-a img1-plain (own generator, seed 20261211)
12 markers, median 4.30px, max 11.18px (marker 12 misread).
**Systematic bias found: mean dx -3.92, mean dy -1.17.**
11 of 12 readings left of true center, 10 of 12 above.
Provisional correction: x +4, y +1. MUST validate on img2/img3 and a fresh
set before trusting — bias may be specific to marker style/rendering.

## 2026-12-11 — set-a img2-busy (ring markers, busy background)
12 markers, median 1.41px, max 7.07px. Bias same direction, smaller:
mean dx -1.75, dy -0.75. Bias depends on marker style (cross -3.9, ring -1.75).

## 2026-12-11 — Mesh Avatar Studio vision-check rerun (fresh calibration)
Applied correction x+4, y+1 from training. Median 1.46px, max 5.00px, PASS.
Previous run without correction: median 3.44px. Correction validated.

## 2026-12-11 — set-b grid vs diagonal (separate frames, Ocean's idea)
Same 12 markers read from grid crop and diagonal crop separately.
Grid raw: median 3.16px, mean dx -2.58. Diagonal raw: median 2.24px,
mean dx -1.58 (every diag reading exactly +1x vs grid — diagonal frame
shifts reading right, reducing bias). Grid+correction(+4,+1): median
1.21px. Diagonal needs smaller correction (~+2,+1). Separate frames work:
no clutter, second frame as cross-check (double reading).

## 2026-12-11 — vision-check third run (fresh calibration, grid+correction)
Median 2.41px, max 6.97px, PASS. Trend: 3.44 (no correction) -> 1.46 ->
2.41. Correction helps on average; run-to-run variance is real, single
markers can still reach ~7px.

## 2026-12-11 — set-c circle frame (Ocean's idea)
Polar frame (rings every 5px, spokes 15deg, center = approx point).
Circle readings identical to grid readings on all 12 markers — reading is
anchored by marker shape, frame adds nothing for point centers. Circle
frame may still help for round features (iris, dome) where radius matters;
untested there. Grid raw set-c: see score output.

## 2026-12-11 — set-d interpolation upscale (Ocean's idea)
LANCZOS-smoothed crops vs NEAREST pixel blocks. Every interp reading
exactly +1x vs nearest, same y — same shift as diagonal frame. Smoothing
moves perceived center right 1px, reducing bias. With own correction
(+3,+1) interp comparable to nearest+correction; no separate gain beyond
the shift. Keep NEAREST for edge work (true pixels), interp optional.

## 2026-12-11 — vision-check fourth run (grid+correction)
See chat report. Trend: 3.44 -> 1.46 -> 2.41 -> fourth run.

## 2026-12-11 — set-e B&W enhanced reading (Ocean's idea)
B&W autocontrast readings identical to color grid on all 12 markers.
Markers already high-contrast; enhancement adds nothing there. Its value
is soft-edge features (eye white vs skin) as second reading, per SKILL.md.

## 2026-12-11 — set-f edge-detection reading
Canny edge overlay readings identical to grid on all 12 markers.
Same conclusion as B&W: enhancement/edge tools add nothing on
high-contrast markers; value is soft-edge real features.
Xingzi eye0 same evening: saturation map separates white/skin,
color sampling y=220 white edge x~225 (opening inner points x235-237,
~10px outside white), edge map traces lash/crease/iris precisely but
cannot choose which parallel line is the opening. Definition pending Ocean.

## 2026-12-11 — vision-check fifth run (grid+correction)
Trend: 3.44 -> 1.46 -> 2.41 -> 1.09 -> fifth run (see chat).
