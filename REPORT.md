# Visual Grid Localization — Method and Measured Results

## Problem

Vision-language models recognize what is in an image far better than
they locate where it is. Asked for coordinates, a model guesses:
the image it sees is downscaled, and no coordinate frame exists in
the picture. In avatar rigging work this produced eye outlines
misaligned by 4-7 px — visible as horizontal lines and ghosting
when the avatar blinked.

## Method

All steps use capabilities the agent already has: image input and
code execution. No model change, no training of weights.

1. **Grid overlay** — draw labeled coordinate lines on the image.
   Read numbers, do not estimate positions.
2. **Staged zoom** — whole image, then crop + enlarge, then tight
   crop. Each stage corrects the previous reading.
3. **Double reading** — read the same point from two crop
   offsets/scales; disagreement over 2 px forces a tighter stage.
4. **Enhanced second readings** — B&W, high-contrast, and line
   (contour) analysis of the same crop. Each catches edges the
   previous reading missed; contour extent numbers settle disputes.
5. **Bias calibration** — measure signed error against known
   answers (synthetic markers, annotated datasets), derive a
   correction, apply it to future readings. Re-measure periodically
   to keep median error below 1 px. This training is autonomous:
   any image with a known answer works, no human judge required.
6. **Mark back and verify** — draw markers on the original, re-read,
   fix anything visibly off target.

## Measured results (2026-12-11)

Calibration: 12 markers, known ground truth, 512x512 working size.

| Reading | Median error |
|---|---|
| Bare grid reading | 3.44 px |
| Grid + bias correction (x+4, y+1) | 1.46 px |
| Best calibrated set | 1.09 px |

Real task: avatar eye openings. Contour analysis showed opening
points 4-7 px beyond the traced eye outline; human hand-correction
then revealed the rule that contour extent is the outer limit, not
the target — inset corners 4-7 px, top edge 2-4 px. After
correction and regenerated blink variants, the avatar was judged
near-perfect in live playback.

## Relation to prior work

Set-of-Mark prompting, grid-cell selection, zoom-refine, and
bias-aware inference each cover one piece. This skill combines
coordinate reading (not cell selection), measured bias correction,
multi-enhancement readings, contour-extent verification, and
autonomous calibration against annotated data.

## Limits

Accuracy floor about ±2 units on a 0-1000 scale for soft edges;
below that, disagreement is definition, not measurement. Symmetry
is not accuracy evidence. Enhancement can create false edges.
