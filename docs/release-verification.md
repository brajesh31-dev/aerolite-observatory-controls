# Release verification

## Source and package gates

1. Validate that the catalogue and module registrations match: `node --test tests/*.test.mjs`.
2. Run the real Chromium matrix with Python Playwright: `python tests/browser.py`.
3. Produce the immutable release candidate: `node scripts/prepare-packages.mjs /tmp/new-output --release`.
4. Pack and clean-install every independent archive and the umbrella, then compare the installed source module bytes with the checked-in originals.
5. Validate archive SHA256 checksums, test the GitHub Pages deployment and inspect the live gallery.
6. The release workflow publishes only to GitHub Packages with the repository's normal scoped token and verifies each version's SHA512 registry integrity. It refuses an existing distinct version and stops on unexpected registry errors.
7. Verify release metadata, exact tag commit and the package archives plus SHA256SUMS before announcing a completed release.

Public npmjs staging and publication are separate and not part of this release workflow.
