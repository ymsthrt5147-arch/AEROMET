# Contributing / 貢献方法

Contributions are welcome in English or Japanese. Please open an issue describing the problem before making large changes. For small corrections, a focused pull request is fine.

1. Fork the repository and create a branch.
2. Explain the change, the affected lesson/lab, and why it is correct.
3. For meteorological explanations, cite a primary or authoritative reference; distinguish physical models from schematic visualization and operational meteorology. Never add proprietary manuals, non-redistributable datasets or personal data.
4. Run the static and browser tests described in the README. Add a regression test where appropriate and attach before/after screenshots for UI changes.
5. Open a pull request using the template. The maintainer reviews correctness, security, accessibility, licensing and educational safety before merging.

## Maintenance policy

Triage reports by type (content, simulation, UI, security). Prioritize unsafe or misleading educational claims and security issues. Review a reproducible change before merge, record substantive changes in CHANGELOG.md, tag tested releases, and state known limitations. Do not fabricate adoption or contributor activity.

## Source layout

`index.html` is the existing editable, standalone HTML/CSS/JavaScript learning application. Script comments and DOM IDs identify the teaching modules. The current single-file architecture is intentionally preserved; modularization with regression coverage is planned. `tests/` contains the verification harness. `docs/` contains source and educational notes.
