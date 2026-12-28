# Package catalogue

The kit is distributed as 61 independent, dependency-free browser ES modules and one umbrella package. GitHub Packages registry availability is determined by the tagged release verification; a source directory alone is not a published package. Public npmjs is a separate distribution channel.

## Umbrella

```sh
npm install @brajesh31-dev/aerolite-observatory-controls --registry=https://npm.pkg.github.com
```

Import a specific subpath to register only the control you need; the package contains its embedded original WebP artwork. Example:

```js
import "@brajesh31-dev/aerolite-observatory-controls/azimuth-bearing";
```

## Individual install commands

| Control | Command | Live demo |
|---|---|---|
| Azimuth Bearing | `npm install @brajesh31-dev/aerolite-azimuth-bearing --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-azimuth-bearing) |
| Dome Aperture | `npm install @brajesh31-dev/aerolite-dome-aperture --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-dome-aperture) |
| Focus Travel | `npm install @brajesh31-dev/aerolite-focus-travel --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-focus-travel) |
| Objective Selector | `npm install @brajesh31-dev/aerolite-objective-selector --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-objective-selector) |
| Elevation Angle | `npm install @brajesh31-dev/aerolite-elevation-angle --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-elevation-angle) |
| Observation Channels | `npm install @brajesh31-dev/aerolite-observation-channels --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-observation-channels) |
| Exposure Timer | `npm install @brajesh31-dev/aerolite-exposure-timer --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-exposure-timer) |
| Filter Wheel | `npm install @brajesh31-dev/aerolite-filter-wheel --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-filter-wheel) |
| Sky Tile Navigator | `npm install @brajesh31-dev/aerolite-sky-tile-navigator --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-sky-tile-navigator) |
| Star Catalogue Search | `npm install @brajesh31-dev/aerolite-star-catalogue-search --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-star-catalogue-search) |
| Session Notes | `npm install @brajesh31-dev/aerolite-session-notes --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-session-notes) |
| Coordinate Plate | `npm install @brajesh31-dev/aerolite-coordinate-plate --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-coordinate-plate) |
| Observation Date | `npm install @brajesh31-dev/aerolite-observation-date --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-observation-date) |
| UTC Offset Clock | `npm install @brajesh31-dev/aerolite-utc-offset-clock --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-utc-offset-clock) |
| Session Duration | `npm install @brajesh31-dev/aerolite-session-duration --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-session-duration) |
| Observation Checklist | `npm install @brajesh31-dev/aerolite-observation-checklist --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-observation-checklist) |
| Target Priority | `npm install @brajesh31-dev/aerolite-target-priority --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-target-priority) |
| Observation Export | `npm install @brajesh31-dev/aerolite-observation-export --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-observation-export) |
| Exposure Bracket | `npm install @brajesh31-dev/aerolite-exposure-bracket --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-exposure-bracket) |
| Optical Magnifier | `npm install @brajesh31-dev/aerolite-optical-magnifier --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-optical-magnifier) |
| Spectral Balance | `npm install @brajesh31-dev/aerolite-spectral-balance --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-spectral-balance) |
| Caliper Unit Converter | `npm install @brajesh31-dev/aerolite-caliper-unit-converter --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-caliper-unit-converter) |
| Aperture Ratio | `npm install @brajesh31-dev/aerolite-aperture-ratio --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-aperture-ratio) |
| Field of View | `npm install @brajesh31-dev/aerolite-field-of-view --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-field-of-view) |
| Focus Lock | `npm install @brajesh31-dev/aerolite-focus-lock --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-focus-lock) |
| Target Range | `npm install @brajesh31-dev/aerolite-target-range --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-target-range) |
| Observation Mode Tabs | `npm install @brajesh31-dev/aerolite-observation-mode-tabs --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-observation-mode-tabs) |
| Notice Beacon | `npm install @brajesh31-dev/aerolite-notice-beacon --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-notice-beacon) |
| Observation Wizard | `npm install @brajesh31-dev/aerolite-observation-wizard --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-observation-wizard) |
| Plate Intake | `npm install @brajesh31-dev/aerolite-plate-intake --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-plate-intake) |
| Pan Joystick | `npm install @brajesh31-dev/aerolite-pan-joystick --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-pan-joystick) |
| Alignment Tolerance | `npm install @brajesh31-dev/aerolite-alignment-tolerance --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-alignment-tolerance) |
| Plate Comparison | `npm install @brajesh31-dev/aerolite-plate-comparison --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-plate-comparison) |
| Session Tag Editor | `npm install @brajesh31-dev/aerolite-session-tag-editor --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-session-tag-editor) |
| Command Palette | `npm install @brajesh31-dev/aerolite-command-palette --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-command-palette) |
| Inspection Accordion | `npm install @brajesh31-dev/aerolite-inspection-accordion --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-inspection-accordion) |
| Record Sorter | `npm install @brajesh31-dev/aerolite-record-sorter --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-record-sorter) |
| Page Counter | `npm install @brajesh31-dev/aerolite-page-counter --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-page-counter) |
| Plate File Queue | `npm install @brajesh31-dev/aerolite-plate-file-queue --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-plate-file-queue) |
| Shortcut Recorder | `npm install @brajesh31-dev/aerolite-shortcut-recorder --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-shortcut-recorder) |
| Contrast Preview | `npm install @brajesh31-dev/aerolite-contrast-preview --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-contrast-preview) |
| Reading Zoom | `npm install @brajesh31-dev/aerolite-reading-zoom --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-reading-zoom) |
| Inline Label Editor | `npm install @brajesh31-dev/aerolite-inline-label-editor --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-inline-label-editor) |
| Character Tally | `npm install @brajesh31-dev/aerolite-character-tally --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-character-tally) |
| Sample Identifier Reveal | `npm install @brajesh31-dev/aerolite-sample-identifier-reveal --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-sample-identifier-reveal) |
| CSV Sample Intake | `npm install @brajesh31-dev/aerolite-csv-sample-intake --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-csv-sample-intake) |
| Angle Register | `npm install @brajesh31-dev/aerolite-angle-register --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-angle-register) |
| Adjustment History | `npm install @brajesh31-dev/aerolite-adjustment-history --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-adjustment-history) |
| Calendar Span | `npm install @brajesh31-dev/aerolite-calendar-span --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-calendar-span) |
| Data Size | `npm install @brajesh31-dev/aerolite-data-size --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-data-size) |
| Two-panel Split | `npm install @brajesh31-dev/aerolite-two-panel-split --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-two-panel-split) |
| Reading Progress | `npm install @brajesh31-dev/aerolite-reading-progress --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-reading-progress) |
| Theme Selector | `npm install @brajesh31-dev/aerolite-theme-selector --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-theme-selector) |
| Aspect Ratio | `npm install @brajesh31-dev/aerolite-aspect-ratio --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-aspect-ratio) |
| Observation Preset | `npm install @brajesh31-dev/aerolite-observation-preset --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-observation-preset) |
| Range Percentage | `npm install @brajesh31-dev/aerolite-range-percentage --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-range-percentage) |
| Numeric Keypad | `npm install @brajesh31-dev/aerolite-numeric-keypad --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-numeric-keypad) |
| Text Direction | `npm install @brajesh31-dev/aerolite-text-direction --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-text-direction) |
| Motion Duration | `npm install @brajesh31-dev/aerolite-motion-duration --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-motion-duration) |
| Dock Transfer | `npm install @brajesh31-dev/aerolite-dock-transfer --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-dock-transfer) |
| Record Terminal | `npm install @brajesh31-dev/aerolite-record-terminal --registry=https://npm.pkg.github.com` | [Open](https://brajesh31-dev.github.io/aerolite-observatory-controls/#control-record-terminal) |

For a public package with restricted registry access, configure an authorized GitHub Packages read credential using normal npm configuration. Never commit a token. You may instead use the checked release archives offline.
