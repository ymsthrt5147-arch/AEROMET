# AEROMET — Aviation Meteorology Lab

A browser-based aviation meteorology education project, developed to make atmospheric mechanisms easier to understand through interactive diagrams, schematic 3D scenes, and fictional weather exercises. The Japanese curriculum is designed for aviation students, instructors, and anyone studying meteorology, with particular relevance to low-altitude and rotary-wing operations.

[日本語](README.ja.md) · [Contributing](CONTRIBUTING.md) · [Model limitations](docs/MODEL_LIMITATIONS.md) · [Source provenance](SOURCE.md) · [Maintainer plan](docs/MAINTENANCE.md)

[Try the browser demo](https://ymsthrt5147-arch.github.io/AEROMET/) · [Releases](https://github.com/ymsthrt5147-arch/AEROMET/releases) · [Verification record](docs/VERIFICATION.md)

[![AEROMET checks](https://github.com/ymsthrt5147-arch/AEROMET/actions/workflows/ci.yml/badge.svg)](https://github.com/ymsthrt5147-arch/AEROMET/actions/workflows/ci.yml)

> Educational software only. **Not for real-world flight planning, dispatch, flight decisions, or weather prediction.** All included sample weather is fictional. No official endorsement or certification is claimed.

## What is included

- 46 Japanese lessons in four levels: foundations, aviation meteorology, combined mechanisms, and integrated interpretation.
- 11 standalone interactive experiments: parcel ascent, stability, wind, fronts, thunderstorms, mountain waves, radiative cooling, sea/land breezes, buoyancy, upper-air diagrams, and cyclone mass balance.
- Schematic 3D and vector visualizations, staged explanations, quizzes and review, with browser-based speech synthesis where supported.
- Fictional METAR/TAF and model-analysis examples, including vertical profiles, route cross-sections and field analysis.
- Local learning progress where browser storage is available. No account, API token or paid service is required for the bundled learning features.

This edition starts with the Academy and experiments. Choose **架空の気象サンプル / Sample** to reveal the fictional-data analysis exercises. Live weather, local AI and managed-update panels are hidden. The offline fixture adapter and Content Security Policy block network data requests. Explicit external reference links may open the relevant official websites.

## Run locally

Download or clone the repository and open `index.html` in a modern browser. Alternatively, serve the folder locally:

```sh
python -m http.server 8000
```

Open `http://localhost:8000/`, select **アカデミーを開く / Academy**, or select **架空の気象サンプル / Sample**. A modern browser with JavaScript and SVG/Canvas support is required. The included page runs without external JS dependencies; browser speech voices and local-storage availability vary by device.

## Why this project matters

Weather knowledge for aviation requires connecting several physical mechanisms, not merely reading a forecast. Accessible, inspectable explanations and educational models can help instructors demonstrate these connections and learners revisit them at their own pace. AEROMET aims to provide reusable examples and a reviewable foundation for aviation meteorology education, particularly in Japanese. This is a goal; broad adoption and independent validation have not yet been established.

## Project status and maintenance

Version **0.76-oss.2** is based on the existing v0.76 learning edition. It is maintained by [ymsthrt5147-arch](https://github.com/ymsthrt5147-arch). See [source provenance](SOURCE.md), the [changelog](CHANGELOG.md), and the [roadmap](docs/ROADMAP.md). This is a new public repository; no external adoption or long-running public maintenance history is claimed. Contributions, corrections to meteorological content, accessibility reports, and test cases are welcome.

Run the static JavaScript/structure checks with `python tests/check_source.py` (Node.js 22 or newer). For browser smoke tests, install Playwright with `python -m pip install -r tests/requirements.txt`, run `python -m playwright install chromium`, then `python tests/smoke.py`. The CI workflow runs these checks on pushes and pull requests.

The [verification record](docs/VERIFICATION.md) links the successful CI run and tested commit, records the published demo checks, and explains the remaining test limitations.

## License and references

Original project code, lesson text and schematic diagrams are offered under the [MIT License](LICENSE). External websites and their materials retain their own terms; see [reference notes](docs/REFERENCES.md). No meteorological authority sponsors or endorses AEROMET.
