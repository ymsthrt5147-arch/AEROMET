# Release checklist

This repository contains the public AEROMET educational edition. Use this checklist for future releases.

1. Review the actual diff and verify the source and permissions of newly introduced text, code, diagrams and fixtures. Preserve third-party notices where applicable.
2. Run `python tests/check_source.py` and `python tests/smoke.py`. Review the GitHub Actions result for the exact commit that will be released.
3. Verify the GitHub Pages demo and the downloadable `index.html`, including Japanese rendering and fictional-data labels.
4. Update CHANGELOG.md and record any testing limitations. Tag the tested commit and publish concise release notes.
5. Triage real feedback and review pull requests. Do not manufacture historical commits, stars, issues, contributors or adoption statistics.

## Program application

Use [CODEX_APPLICATION.md](CODEX_APPLICATION.md) for the official form and repository fields. Public repository setup is one part of preparation; usage, ecosystem importance and active maintenance remain selection considerations. Submit only accurate personal and project information.
