# Maintenance and contribution plan

Maintainer: [ymsthrt5147-arch](https://github.com/ymsthrt5147-arch). Public work is tracked in this repository's actual commits, issues, pull requests and releases.

## Review workflow

1. Reproduce an issue using its lesson, input conditions and browser details.
2. For content or model changes, check the cited primary source and state the assumptions and units.
3. Make a focused change, run static/model checks and browser smoke tests, and review its diff.
4. Record user-visible changes and limitations in the changelog; tag a tested release.

Scientific corrections, accessibility problems and failures that confuse fictional data with real weather receive priority. Do not accept unreviewed generated explanations as scientific validation.

## Planned use of Codex

Codex can assist the maintainer with reproducing bugs, reviewing JavaScript changes, writing meaningful regression tests, separating calculations from rendering, checking documentation consistency, and preparing releases. The maintainer remains responsible for accepting changes and reviewing aviation/meteorology content. This is a proposed workflow; the repository does not include an API-powered review bot, paid integration or autonomous publishing service.

## Initial contribution areas

- Review the assumptions and units in one of the 11 standalone experiments.
- Improve keyboard access and reduced-motion behavior with a reproducible browser test.
- Translate a lesson into English while preserving its scientific meaning and cited sources.
- Modularize one pure calculation with regression coverage, preserving the downloadable standalone page.

These are invitations to real contributions. The initial release makes no claim of an existing external contributor community or broad adoption.
