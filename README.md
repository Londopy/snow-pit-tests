# snow-pit-tests

[![changelog](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/Londopy/snow-pit-tests/gh-pages/changelog-badge.json)](CHANGELOG.md)
[![License](https://img.shields.io/github/license/Londopy/snow-pit-tests)](LICENSE)

**Watch each snowpack stability test get built, loaded and recorded, one step at a time.**

An interactive 3D walkthrough of the common snow pit tests, in a single static page.
Open it at **https://londopy.github.io/snow-pit-tests/**.

<p align="center">
  <img src="docs/screenshot.png" alt="The extended column test after tap 12, with the fracture across the whole column and the result ECTP12" width="720">
</p>

## What it covers

- Digging the pit
- Hand hardness profile
- Compression test (CT)
- Extended column test (ECT), with ECTP, ECTN, ECTX and ECTPV outcomes
- Propagation saw test (PST), with END, ARR and SF outcomes

Each test animates step by step, with dimensions labelled and notes on how the result is
written down. Drag to rotate the view, scrub the timeline, and switch between outcomes on
the ECT and PST.

## Run it locally

Open `index.html` in a browser, or serve the folder:

```
python -m http.server 8000
```

three.js (r128) and the fonts load from public CDNs, so the first load needs an internet
connection.

## How it works

Everything is in `index.html`: the styles, the notes for each test, and one script that
builds the snowpack out of three.js boxes and moves the tools along a timeline. There is
no build step. GitHub Pages serves the `main` branch as it is.

## Disclaimer

This is a learning aid, not avalanche training. A single pit is one data point on one
slope. Take an avalanche course, read your local forecast, and never use a test result as
permission to ski a slope.

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md), and add a
line under `Unreleased` in [CHANGELOG.md](CHANGELOG.md) with any change.

## License

MIT. See [LICENSE](LICENSE).
