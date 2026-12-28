# Aerolite Observatory Controls
Original, independently packaged web components inspired by optical instruments and observatory mechanics.

[Live gallery](https://brajesh31-dev.github.io/aerolite-observatory-controls/)

![Dome instrument concept](assets/dome-frame.webp)

## Current catalogue
- Azimuth Bearing — calibrated 0–359° pointer and cardinal output.
- Dome Aperture — reversible mechanical open/close.
- Focus Travel — 0–100 mm moving carriage.

Target: 61 original controls. Current development builds are not final releases.

## Local development
Serve the repository via `python -m http.server 8000`. Run `node --test tests/*.test.mjs` for source checks. Each control is a self-contained native custom element module with embedded original WebP layers and no runtime dependencies.

## Packaging
`node scripts/prepare-packages.mjs /tmp/aerolite-build` prepares individual and umbrella npm package directories offline. Registry availability will be documented only after verification.

## Rights and scope
Original illustrative artwork; not real equipment or an astronomical measurement system. MIT code; see NOTICE.
