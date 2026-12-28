# Aerolite control craftsmanship
Scope: original native custom elements for the Aerolite Observatory control collection.

## Design language
- Cool ivory catalogue; midnight indigo instrument benches, champagne metal, blue glass, restrained amber/red indicators.
- Separate original transparent WebP layers for housing and moving part. A still image is never the control.
- Mechanisms must visibly change state: pointer pivots around the physical eyelet, shutter overlays the aperture, carriage follows its track, lamps illuminate independently. Inspect z-index and centre of rotation in the live browser.
- Use consistent visual material, not identical layouts or duplicated tasks. Each component must solve a separate practical UI interaction.

## Implementation
Use a single standalone ES module with native controls, embedded WebP assets, no dependency, explicit labels and accessible state, a local reset callback and reduced motion. Do not connect the fictional instruments to physical equipment. Avoid autoplay timers that make claims about calibration; countdowns are local UI simulations and must pause, resume, reset and stop on disconnection. Avoid rapid announcements.

## Before publishing
1. Inspect the new imagery at normal size and ensure no chroma background remains.
2. Implement and test actual behavior forward and reverse; consider pointer, keyboard, boundaries and invalid input.
3. Check the catalogue and image decode, 930/390/320px with normal and reduced motion, no horizontal overflow.
4. Verify individual and umbrella archives install offline and contain the exact module bytes.
5. Update the catalogue revision for modified modules to avoid stale cache. Commit genuine file changes, verify source tree, CI, Pages, then immutable release only after all 61 controls meet the gate.
