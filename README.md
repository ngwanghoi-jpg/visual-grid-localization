# Visual Grid Localization

Precise visual localization for vision-language models: grid overlay,
staged zoom, bias calibration, and multi-reading verification.

A general vision model estimating position in words is unreliable: the
image is downscaled before viewing and coordinates are guessed, not
measured. This skill fixes each cause with procedure, using only
capabilities the agent already has (image input + code execution).

Measured result (2026-12-11): median localization error 3.44 px bare
reading, 1.09-1.46 px with grid + bias correction, on 512x512 avatar
work. Target: below 1 px with periodic autonomous calibration.

## Contents

- `SKILL.md` — the full procedure (drop into your agent's skills folder)
- `REPORT.md` — method and measured results
- `training/` — calibration set generator and scorer

## License

AGPLv3. Designed by Ocean, implemented and calibrated with MB (Muse).
