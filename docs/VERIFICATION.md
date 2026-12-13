# Verification record — 2026-12-14 JST

## 0.76-oss.2

### Tested source and CI

- Successful [GitHub Actions run 49179010184](https://github.com/ymsthrt5147-arch/AEROMET/actions/runs/49179010184).
- Tested source commit: [`f6a4c449d0ac9e50585bc810957c02c5e946bb7b`](https://github.com/ymsthrt5147-arch/AEROMET/commit/f6a4c449d0ac9e50585bc810957c02c5e946bb7b).
- Runner: Ubuntu 24.04. The workflow pins this runner after an incompatible Ubuntu 26.04 environment was selected by `ubuntu-latest`.
- SHA-256 of the tested `index.html`: `b5fc05e77e6a7058377bf51643a67959fe2e0c57f1074505ae4a9899bc7aaba0`.

### Static and model checks

- Static inspection and `node --check`: 64 inline scripts passed.
- UTF-8 declaration in the first 1,024 bytes, early viewport/title, no duplicate DOM IDs: passed.
- Parcel, wind, stability and mountain-wave numerical sanity checks: passed. These cover selected properties, not all scientific content.
- Fictional METAR fixture markers and fail-closed API adapter: passed.
- Bounded source review: no common credential patterns, private email addresses, embedded external JS runtime or raster image found.

### Chromium HTTP tests

The successful CI run loaded the application over HTTP and passed at both 1440 × 900 and 390 × 844 viewports. Each viewport check confirmed that the Academy explanation advances, changing parcel input updates the LCL, all 11 laboratory sections are present, the fictional briefing and five sample controls work, unsupported panels are hidden, and the live API is blocked. No page errors, console errors or external HTTP requests were observed. Horizontal overflow was **0 px** at both sizes.

### Published demo checks

The live [GitHub Pages demo](https://ymsthrt5147-arch.github.io/AEROMET/) was also opened and exercised: advancing a lesson, changing parcel temperature from 24 °C to 25 °C (LCL changed from 750 m to 875 m), opening the fictional sample, and displaying field and route examples. No application console errors were observed; errors originating from the browser extension were excluded from application results.

### Scope and limitations

Local Chromium was unavailable in the preparation workspace; the current browser results above come from GitHub Actions and the live demo check. These are targeted smoke and regression tests, not exhaustive verification of every control or scientific explanation. No physical iOS/Safari, Firefox, complete scientific review or legal audit is claimed. Later documentation-only edits do not change the tested application hash; code changes require another CI run.

## Earlier candidate 0.76-oss.1

The earlier preparation recorded embedded Playwright smoke tests at 1440 × 900 and 390 × 844, including initialization, sample displays and no external requests. Those earlier results do not validate the changes in 0.76-oss.2. The current CI workflow uses real HTTP navigation and stricter assertions.
