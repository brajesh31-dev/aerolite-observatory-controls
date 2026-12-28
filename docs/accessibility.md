# Accessibility and interaction contract

## Native interaction

Every component registers an independent custom element. Controls use native input, select, button and form semantics as appropriate; visible status text accompanies visual movement. A local Reset action restores the demo without affecting other elements.

## Keyboard and motion

- Native sliders accept arrow keys, Home and End. Form controls use standard focus navigation, validation and activation.
- The command palette, target navigation and tabs provide contextual keyboard handling; focus is scoped to the active element.
- Most nonessential transitions are disabled with a shadow-root reduced-motion media query. Native status and actual state remain functional.
- Artwork layers are decorative where the associated control and output already communicate their purpose.
- The contrast preview is an educational calculation. Real application contrast and accessibility still require an audit in the consuming layout.

## Verification

The browser matrix tests wide desktop (930px), typical mobile (390px), compact mobile (320px), each with default and reduced motion. It checks actual control registration, image decode, page overflow and meaningful interactions including reversals, file validation, keyboard input and exact computations. This is a test suite, not a certification of full WCAG compliance.
