# Aerolite Observatory Controls
Original, independently packaged web components inspired by optical instruments and observatory mechanics.

[Live gallery](https://brajesh31-dev.github.io/aerolite-observatory-controls/)

![Dome instrument concept](assets/dome-frame.webp)

## Current catalogue
- [Azimuth Bearing](controls/azimuth-bearing.mjs) — A reversible mechanical compass needle with accurate 0–359° bearing and cardinal output.
- [Dome Aperture](controls/dome-aperture.mjs) — An interruptible shutter mechanism with open and closed states.
- [Focus Travel](controls/focus-travel.mjs) — A calibrated 0–100 mm focus rail with moving carriage and keyboard control.
- [Objective Selector](controls/objective-selector.mjs) — Select 10×, 25× or 50× and rotate the physical lens turret.
- [Elevation Angle](controls/elevation-angle.mjs) — Enter or step a bounded 0–90° elevation, with a moving precision arm.
- [Observation Channels](controls/observation-channels.mjs) — Toggle four independent channels, with illuminated state indicators and live count.
- [Exposure Timer](controls/exposure-timer.mjs) — A real 1–120 second countdown with pause, resume, mechanical pointer and reset.
- [Filter Wheel](controls/filter-wheel.mjs) — Rotate the four-position holder and preview amber, blue, green or clear filter glass.
- [Sky Tile Navigator](controls/sky-tile-navigator.mjs) — Move the optical finder across seven-by-seven coordinates with pointer or keyboard.
- [Star Catalogue Search](controls/star-catalogue-search.mjs) — Filter sample star names, choose a result and expose its moving index card.
- [Session Notes](controls/session-notes.mjs) — Record a local note, save, clear and undo with a hinged cover.
- [Coordinate Plate](controls/coordinate-plate.mjs) — Validate right ascension and declination and copy the precise formatted coordinates.
- [Observation Date](controls/observation-date.mjs) — Step or choose an actual calendar date with leap-day and boundary handling.
- [UTC Offset Clock](controls/utc-offset-clock.mjs) — Convert UTC time to selected fixed offsets with dual pointers and day rollover.
- [Session Duration](controls/session-duration.mjs) — Calculate usable minutes for overnight sessions, subtract a break and reject invalid durations.
- [Observation Checklist](controls/observation-checklist.mjs) — Three individually tracked tasks with a native mixed-state master and lit indicators.
- [Target Priority](controls/target-priority.mjs) — Reorder three sample targets with actual moving tokens and bounded up/down actions.
- [Observation Export](controls/observation-export.mjs) — Download real sample JSON or CSV records, with optional notes and cartridge movement.
- [Exposure Bracket](controls/exposure-bracket.mjs) — Calculate three exposure times from a base duration and EV separation.
- [Optical Magnifier](controls/optical-magnifier.mjs) — Inspect an original star image through a real movable and adjustable zoom lens.
- [Spectral Balance](controls/spectral-balance.mjs) — Mix three channels accurately and view the resulting hex color in glass.
- [Caliper Unit Converter](controls/caliper-unit-converter.mjs) — Move a precision jaw, convert millimeters to inches and reverse across bounded values.
- [Aperture Ratio](controls/aperture-ratio.mjs) — Calculate focal ratio from focal length and aperture, with a moving iris visualization.
- [Field of View](controls/field-of-view.mjs) — Estimate true angular field from apparent angle and magnification, with moving reticle.
- [Focus Lock](controls/focus-lock.mjs) — Lock and unlock a fine-focus slider with a physical latch and retained value.
- [Target Range](controls/target-range.mjs) — Adjust bounded minimum and maximum angles with two independently moving stops.
- [Observation Mode Tabs](controls/observation-mode-tabs.mjs) — Switch distinct content panels using three illuminated modes and keyboard navigation.
- [Notice Beacon](controls/notice-beacon.mjs) — Dismiss and restore a sample notice with a physical warning jewel and focus return.
- [Observation Wizard](controls/observation-wizard.mjs) — Complete three steps with required inputs, back navigation and a local plan summary.
- [Plate Intake](controls/plate-intake.mjs) — Choose and decode a real local PNG, JPEG or WebP; preview and remove without upload.
- [Pan Joystick](controls/pan-joystick.mjs) — Drag or use arrows to move a two-axis mechanical knob and read bounded coordinates.
- [Alignment Tolerance](controls/alignment-tolerance.mjs) — Compute radial deviation from X/Y offsets and indicate whether it meets a chosen limit.
- [Plate Comparison](controls/plate-comparison.mjs) — Reveal a contrast-processed original star image with a reversible physical divider.
- [Session Tag Editor](controls/session-tag-editor.mjs) — Add up to three unique local tags, remove them, and animate their physical rack positions.
- [Command Palette](controls/command-palette.mjs) — Filter sample local commands, navigate with arrow keys and select a demo action.
- [Inspection Accordion](controls/inspection-accordion.mjs) — Open and close independent inspection compartments with native keyboard disclosures.
- [Record Sorter](controls/record-sorter.mjs) — Sort synthetic records by name or exposure, reverse order and see moving physical labels.
- [Page Counter](controls/page-counter.mjs) — Navigate three pages of sample observation records with bounded previous and next actions.
- [Plate File Queue](controls/plate-file-queue.mjs) — Queue up to three local image file names, ignore invalid and duplicate files, and remove entries.
- [Shortcut Recorder](controls/shortcut-recorder.mjs) — Record a local focused key combination; Escape cancels and Clear removes it.
- [Contrast Preview](controls/contrast-preview.mjs) — Calculate relative-luminance contrast and show the actual foreground/background combinations.
- [Reading Zoom](controls/reading-zoom.mjs) — Resize actual sample text from 12 to 28px with an articulated optical loupe.
- [Inline Label Editor](controls/inline-label-editor.mjs) — Edit a real local label with save, cancel, Escape and focus recovery.
- [Character Tally](controls/character-tally.mjs) — Count Unicode code points and whitespace-separated words in a local caption.
- [Sample Identifier Reveal](controls/sample-identifier-reveal.mjs) — Reveal or re-mask a fictional sample identifier using a moving shutter.
- [CSV Sample Intake](controls/csv-sample-intake.mjs) — Parse real local two-column target/seconds CSV, summarize records and preserve data on errors.
- [Angle Register](controls/angle-register.mjs) — Convert signed decimal degrees to degrees, arcminutes and rounded arcseconds.
- [Adjustment History](controls/adjustment-history.mjs) — Adjust a bounded value, undo/redo revisions and discard redo after a new change.
- [Calendar Span](controls/calendar-span.mjs) — Compute actual UTC calendar-day differences with leap-day and reversed-date handling.
- [Data Size](controls/data-size.mjs) — Convert exact byte counts to binary KiB, MiB, GiB or decimal MB.
- [Two-panel Split](controls/two-panel-split.mjs) — Resize a real two-pane console with bounded keyboard-accessible adjustment.
- [Reading Progress](controls/reading-progress.mjs) — Track real local reading scroll with a moving carriage and reversible navigation.
- [Theme Selector](controls/theme-selector.mjs) — Switch an actual local preview between day and night palettes.
- [Aspect Ratio](controls/aspect-ratio.mjs) — Select four actual composition geometries in an optical viewfinder.
- [Observation Preset](controls/observation-preset.mjs) — Apply coherent three-value presets and edit an actual custom setting.
- [Range Percentage](controls/range-percentage.mjs) — Calculate a value’s genuine percentage within bounded minimum and maximum.
- [Numeric Keypad](controls/numeric-keypad.mjs) — Enter up to six local sample digits, preserve leading zeros, delete and clear.
- [Text Direction](controls/text-direction.mjs) — Render actual text direction and logical start alignment in automatic, LTR or RTL modes.
- [Motion Duration](controls/motion-duration.mjs) — Control real transition duration and reverse the pointer with reduced-motion support.
- [Dock Transfer](controls/dock-transfer.mjs) — Move one sample plate between reader and storage with actual exclusive state.
- [Record Terminal](controls/record-terminal.mjs) — Validate and save a local observation snapshot with an animated record cartridge.

## Local development
Serve the repository via `python -m http.server 8000`. Run `node --test tests/*.test.mjs` for source checks. Each control is a self-contained native custom element module with embedded original WebP layers and no runtime dependencies.

## Packaging
`node scripts/prepare-packages.mjs /tmp/aerolite-build` prepares individual and umbrella npm package directories offline. Registry availability will be documented only after verification.

## Installation and verification

- [Individual and umbrella install commands](docs/package-catalog.md)
- [Architecture](docs/architecture.md)
- [Accessibility and interaction contract](docs/accessibility.md)
- [Release verification](docs/release-verification.md)

## Rights and scope
Original illustrative artwork; not real equipment or an astronomical measurement system. MIT code; see NOTICE.
