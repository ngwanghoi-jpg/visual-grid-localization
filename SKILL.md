# Visual Grid Localization

Precise visual localization by grid overlay + staged zoom + coordinate reading.
Designed by Ocean, tested 2026-12-11 (youngest son's fingertips in a photo).
Use whenever a position in an image must be stated precisely: avatar eye/feature
placement, screenshot element location, comparing symmetry, marking points.

## Principle

A general vision model estimating position in words ("偏左少少") is unreliable:
the image is downscaled before viewing and coordinates are guessed, not measured.
Fix each cause:
- **Grid overlay** = coordinate frame. Read numbers, don't estimate positions.
- **Size to the viewing limit** = no detail lost to downscaling; grid lines and
  labels stay legible.
- **Staged zoom** = each stage corrects the previous stage's reading.
- **Mark back and re-read** = closed verification loop. Ocean is the final judge.

Accuracy floor: about ±2 units on a 0-1000 scale (≈ ±3 px on a 1290px image).
Below that, disagreement is definition and soft edges, not measurement.
Never claim precision beyond the floor.

## Coordinate system

Always 0-1000 normalized, x right, y down, origin top-left.
Stage-2/3 grid labels are in ORIGINAL image coordinates, so readings need
no conversion. Any mapping back is arithmetic, never estimation.

## Procedure

### Stage 1 — whole image grid
Draw grid lines every 100 units with yellow labels (x along top, y along left),
red lines width 2, on the image at native size. Read it; note the approximate
box containing each target.

### Stage 2 — crop + enlarge
Crop each target region with margin, enlarge ~4x, draw grid every 10 units
(major lines + labels every 20, labels in original coordinates). Read each
target's coordinate by interpolating between lines. Expected error ±3-6 units.

### Stage 3 — tight crop (only when precision matters)
Crop tightly around one target (~50x60 units), enlarge ~14x, grid every
2 units (major + labels every 10). Read again; expect correction of the
stage-2 reading by a few units — that correction is the method working.

### Verify
Draw numbered markers (circle + center dot + label) on the ORIGINAL image,
read the marked image yourself, fix any marker visibly off target, then
present to Ocean. His eye is the final verdict; if he says 唔中, ask which
direction / which definition, re-mark, re-verify. Never argue the point.

### Double reading (added 2026-12-11, Ocean approved)
For any reading that will be acted on, read the same point twice from
different crop offsets/scales and average. If the two readings differ by
more than 2 units (or 2 px in source-pixel work), go to stage 3 before
using the number. This cuts random reading error; it does not fix a wrong
definition — agree the definition first.

### Color sampling (added 2026-12-11, Ocean approved)
When the task is color as well as position (e.g. repainting an avatar
closed-eye dome to blend into skin), sample RGB at grid points with PIL
and work from numbers: sample the target area and the surrounding skin at
several grid coordinates, compute the gradient, paint to the measured
values, then re-sample the result and compare. Never eyeball color.

### Training records (added 2026-12-11, Ocean's idea)
A readings table only means something against a known answer. When ground
truth exists — calibration key, Ocean's corrected reading — record
reading vs truth with signed error (dx, dy) per point. Accumulated records
show systematic bias (e.g. readings consistently +x), which can then be
corrected in future readings. Without ground truth, a table is just a log;
do not present it as accuracy evidence.
First record: Mesh Avatar Studio vision-check 2026-12-11, 12 markers,
median error 3.44 px, max 5.34 px, PASS (median ≤4, max ≤10).
Answer file: studio/work/vision-check-20261211/answer.json.
Training system: training/ (generate.py sealed answers, score.py, RECORDS.md).
Measured bias (2026-12-11): readings sit left/up of true center.
Cross markers mean dx -3.9, ring markers -1.75, diagonal frame -1.58.
Correction x+4, y+1 validated on fresh vision-check: median 3.44 -> 1.46 px.
Diagonal frame (Ocean's idea, separate image, 45° lines, labels only):
use as the double-reading second frame; its own correction is ~x+2, y+1.
Grid+correction best so far (median 1.21 px, set-b).
Circle frame: identical readings for point centers, no gain; reserve for
round features (iris/dome radius). Interpolation upscale: readings shift
exactly +1x vs NEAREST, corrected results identical; NEAREST for edges.
DECIDED 2026-12-11 (Ocean): grid+correction primary, diagonal or interp
as second reading, circle only for round features. Bias stable across
sets (dx -3.4 to -4.1); re-measure correction periodically with fresh sets.

### Enhanced-image second reading (added 2026-12-11, Ocean's idea)
Localization bias is systematic and correctable; recognition — which edge
is the feature — is a definition problem correction cannot fix. For
soft-edge features (eye white vs skin), read twice: original crop, then a
B&W autocontrast or high-contrast version of the same crop. Enhancement
sharpens real edges (eye white, lash line) but can create false ones
(crease shadow becomes a dark band; skin detail blows out). Agreement
between the two readings = trustworthy; disagreement marks a definition-
ambiguous spot — ask Ocean or state the definition before using the number.
Tested 2026-12-11: B&W (set-e) and Canny edge overlay (set-f) readings
identical to grid on all markers — no gain on high-contrast targets.
Saturation map separates eye white (dark) from skin (gray); color
sampling gives numeric boundary (Xingzi eye0 y=220: white edge x~225,
sat 44 vs skin sat 146); edge map traces lash/crease/iris precisely but
cannot choose between parallel lines. Tools settle where edges are;
which edge counts remains a definition for Ocean.

### Line analysis (added 2026-12-11, Ocean's idea)
Beyond drawing edges: extract contours (cv2 Canny + findContours), get each
line's point coordinates, then measure the line itself — length, extent,
y-at-x samples, curvature/flat segments, distance between parallel lines
(crease vs lash), shape change across states (open/half/closed).
Xingzi eye0 first run: main eye contour x177-230 (opening inner point
x237 sits beyond the traced outline), crease line y~202, lash line
y206-212, lower lid y226-230. A flat segment where an arc should be
(e.g. half-closed horizontal line) shows up in the numbers.

### Full verification loop (proven 2026-12-11 night, Xingzi eyes)
When a boundary must be right (rig opening vs eye), run the readings in
sequence, each catching what the previous missed, and present each stage
to Ocean before correcting:
1. Color crop + grid + current points drawn — gross placement.
2. B&W + grid — soft edges (white vs skin) separate.
3. High-contrast (autocontrast) + grid — boundary sharpens further.
4. Line analysis + grid — contour extent numbers settle disputes:
   a point beyond the traced contour extent is wrong by that many px.
Correct from the numbers, rebuild, Ocean verifies in the editor
(Pinggy tunnel to local Vite; see memory 2026-12-04 recipe).
Result: eye0 x177-230, eye1 x282-330, Ocean verdict 近乎完成.
Ocean then hand-tuned tighter (eye0 x184-230, eye1 x284-326) —
his drag is final; compare numerically, never overwrite his save.
Rule (Ocean): MB locates positions accurately; the studio's rules
animate. Never repaint source/sprite images to fix a rig problem.
Calibration from Ocean's hand correction (same night, point-by-point):
contour extent is the OUTER limit, not the target. Ocean inset the
opening from my contour-extent points: outer corner 4-7 px inward
(lash tip excluded), top edge 2-4 px down (below crease/lash band),
inner-upper segment 3-5 px inward+down; bottom edge unchanged.
So: measure contour extent, then inset corners ~5 px, top ~3 px.
Mean delta dy +0.7..+1.1 (my points sat high). Eye motion depends on
this inset — points on the lash tip/crease drag skin when blinking.

### Rejected: symmetry as accuracy proof (Ocean, 2026-12-11)
Left-right symmetry checks are NOT reliable accuracy evidence — faces are
not perfectly symmetric. Symmetry may flag a gross error; never use it to
claim a reading is correct.

## Definitions (agree before measuring when ambiguous)

- **Fingertip** = pad center facing the camera, NOT the topmost silhouette
  edge. (Ocean's definition, calibrated 2026-12-11: MB read (427,621)
  top edge; Ocean read (422,634) pad center. Ocean is right for a finger
  curled toward camera.)
- For any feature, state which point is being measured (center / edge /
  corner) before reading. Most residual disagreement is definition.

## Pitfalls

- Grid too dense = labels illegible after downscaling. Match spacing to the
  precision needed at that stage.
- Enlargement cannot create detail: soft edges stay soft. Report the floor.
- Keep markers small enough not to cover the target; offset labels.
- **Crop-origin truncation shifts every marker.** Computing crop bounds with
  `int(gx/1000*W)` then mapping points by proportion introduces a systematic
  offset (~1 unit, spotted by Ocean 2026-12-11). Map points exactly instead:
  `px = (gx/1000*W - px0) * scale` using the actual integer crop origin px0,
  same for y. Grid lines and markers must use the same exact mapping.
- Symmetry is not accuracy evidence (Ocean, 2026-12-11): faces are
  asymmetric; use it only to flag gross errors.
- Family photos: mark and return to Ocean only; never upload anywhere.

## OCR (added 2026-12-11 at Ocean's request)

For screenshots / small dense text, run OCR first and use its boxes as
coordinates instead of eyeballing text positions:
`~/workspace/.venv-int8/bin/python` + `rapidocr_onnxruntime` (RapidOCR,
Chinese+English models bundled, CPU, ~11s per phone screenshot).
Test 2026-12-11 on the 隱智 app screenshot: 21 boxes, coordinates correct,
text mostly correct. Known errors: Cantonese colloquial characters
（擬識→凝識， 冇→有， 俾→碑）, occasional Simplified output （傳送→传送）.
Use OCR for location and rough reading; verify exact wording by eye,
especially Cantonese. Example script: `~/workspace/grid-test/ocr_test.py`.

## Implementation

Python + PIL (`~/workspace/.venv-int8/bin/python`). Working examples from the
2026-12-11 test in `~/workspace/grid-test/` (make_grid.py, crop_hands.py,
stage3.py, mark.py) — adapt paths/boxes per task, keep the parameters above.
Font: DejaVuSans-Bold; labels black on yellow; lines red, minor lines light red.

### Autonomous training (Ocean, 2026-12-12)
Human judge is not the essential part. Any image with a known answer
(calibration sets, annotated datasets) enables autonomous training:
read, compare with truth, update bias correction, repeat. Target:
median error below 1 px = near-perfect. Current best 1.09 px.
Periodic autonomous training (Ocean approved 2026-12-12): run a fresh
calibration set regularly, update bias correction, keep median <1px.
Data sources by difficulty: (1) synthetic markers (exact truth,
unlimited, easiest); (2) facial landmarks WFLW/300W (98/68 pts);
(3) COCO person keypoints (17 joints, occlusion flags);
(4) GUI screenshots ScreenSpot (element centers).
~100-300 points per round gives a stable bias estimate; rotate types
so correction generalizes beyond one image kind.
