# Verification record — 2026-12-14 JST

## 0.76-oss.2

- Static inspection and `node --check`: 64 inline scripts passed.
- UTF-8 declaration in the first 1,024 bytes, early viewport/title, no duplicate DOM IDs: passed.
- Parcel, wind, stability and mountain-wave numerical sanity checks: passed. These cover selected properties, not all scientific content.
- Fictional METAR fixture markers and fail-closed API adapter: passed.
- Bounded source review: no common credential patterns, private email addresses, embedded external JS runtime or raster image found.
- Local Chromium was unavailable in the preparation environment. The strengthened HTTP browser tests are intended to run on GitHub Actions; inspect the actual workflow result for the release commit.
- No physical iOS/Safari, Firefox, complete scientific review or legal audit is claimed.

## Earlier candidate 0.76-oss.1

The earlier preparation recorded embedded Playwright smoke tests at 1440 × 900 and 390 × 844, including initialization, sample displays and no external requests. Those earlier results do not validate the changes in 0.76-oss.2. The current CI workflow uses real HTTP navigation and stricter assertions.
