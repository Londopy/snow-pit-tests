# snow-pit-tests

[![changelog](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/Londopy/snow-pit-tests/gh-pages/changelog-badge.json)](CHANGELOG.md)
[![License](https://img.shields.io/github/license/Londopy/snow-pit-tests)](LICENSE)

**Watch each snowpack stability test get built, loaded and recorded, one step at a time.**

An interactive 3D walkthrough of the common snow pit tests, in a single static page.
Open it at **https://londo.me/snow-pit-tests/**.

<p align="center">
  <img src="docs/screenshot.png" alt="The extended column test on tap 12, with the fracture running along the weak layer and the result ECTP12" width="720">
</p>

## What it covers

- Digging the pit
- Hand hardness profile
- Compression test (CT), with sudden planar, sudden collapse, resistant planar,
  progressive compression and no-fracture outcomes
- Extended column test (ECT), with ECTP, ECTN, ECTX and ECTPV outcomes
- Propagation saw test (PST), with END, ARR and SF outcomes

Each test animates step by step, with dimensions labelled and notes on how the result is
written down.

## Using it

Pick a test, then pick a result to see how that outcome plays out. The marks on the
timeline are the steps: jump between them with the buttons either side of Play, drag the
timeline to scrub, and change the speed with the button on the right. Drag the 3D view to
rotate it, and zoom with the buttons in its corner or a pinch.

| Key | What it does |
|---|---|
| Space | Play or pause (on a focused button such as Next, it presses that button) |
| Left / Right | Previous or next step |
| Arrow keys, with the 3D view focused | Rotate |
| `+` / `-`, with the 3D view focused | Zoom |
| `0`, with the 3D view focused | Reset the view |

The address changes as you go, so a link opens the same test and result. For example,
`https://londo.me/snow-pit-tests/#ect-n` opens the extended column test on ECTN.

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

## Sources

The compression test fracture types (SP, SC, RP, PC, BRK) follow the definitions in
van Herwijnen and Jamieson, [Fracture Character in Compression Tests](https://arc.lib.montana.edu/snow-science/item/1073),
International Snow Science Workshop, 2004.

## Disclaimer

This is a learning aid, not avalanche training. A single pit is one data point on one
slope. Take an avalanche course, read your local forecast, and never use a test result as
permission to ski a slope.

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md), and add a
line under `Unreleased` in [CHANGELOG.md](CHANGELOG.md) with any change.

## License

MIT. See [LICENSE](LICENSE).
