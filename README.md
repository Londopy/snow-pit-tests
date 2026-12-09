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
- Deep tap test (DT), for a weak layer too deep for the compression test
- Extended column test (ECT), with ECTP, ECTN, ECTX and ECTPV outcomes
- Rutschblock (RB), with the block releasing on the second, fourth or sixth loading step,
  or not at all
- Propagation saw test (PST), with END, ARR and SF outcomes
- Shovel shear and shovel tilt tests
- Quick checks that need no pit: the pole probe, the hand pit and the hand shear

Each test animates step by step, with dimensions labelled and notes on how the result is
written down. The hand hardness tab draws the example snowpack's profile to scale and
checks each layer boundary for five structural warning signs. Below the tests there is a
glossary and the list of sources.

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
`https://londo.me/snow-pit-tests/#ect-n` opens the extended column test on ECTN. Copy link
puts the current address on the clipboard.

Under the timeline:

- **Steps as text** lists the steps of the current test. Each one is a button that jumps
  to that step, so the page can be followed without watching the animation.
- **Quiz me** plays a random test without showing how it is recorded, and asks you to
  pick the line you would write down. "Read the code" turns it around: you get the line
  and pick what happened. "Hide the captions" takes away the running description as
  well. `#quiz` opens the page straight into it.
- **Print field card** prints a one-page summary of how each test is built and recorded.
- **cm / in** switches the dimensions between centimetres and inches. Recorded results
  stay in centimetres, since that is how they are written.

Further down:

- **Write down your own result** turns what you saw in a real pit into the field-book
  line, such as `CTM14 (SP) down 45`, and says what it means. Add to log keeps it, with an
  optional note.
- **Pit log** lists the results you have added, to copy or print.
- **Draw your own profile** takes each layer's depth, hand hardness, and optionally its
  grain type and size. It draws the hardness profile and counts the warning signs at each
  boundary between layers.

The log and the profile are saved in your browser, on your device. Nothing is sent
anywhere.

The page works offline once it has loaded, which helps where the signal is poor. On a
phone you can also add it to the home screen from the browser menu, and it then opens
like an app.

## Run it locally

Open `index.html` in a browser, or serve the folder:

```
python -m http.server 8000
```

Opening the file directly works, but the offline cache needs the page to be served over
HTTPS, so it only applies to the published site.

## How it works

Everything is in `index.html`: the styles, the notes for each test, and one script that
builds the snowpack out of three.js boxes and moves the tools along a timeline. There is
no build step. GitHub Pages serves the `main` branch as it is.

three.js (r128) is in `vendor/` and the fonts (IBM Plex Sans, IBM Plex Mono, Space Grotesk)
are in `fonts/`, each with its license, so the page makes no requests to other sites.
`sw.js` caches the page and those files for offline use and refreshes them in the
background on each visit, so a change shows up the second time someone opens the page. If
you add a file the page needs, add it to the list at the top of `sw.js` and raise the
cache number. `manifest.webmanifest` and the PNGs in `icons/` are what let a phone add
the page to its home screen. The PNGs are drawn from `favicon.svg`.

## Sources

- American Avalanche Association, [Snow, Weather, and Avalanches: Observation Guidelines for Avalanche Programs in the United States](https://www.americanavalancheassociation.org/swag), 4th edition, 2022.
- van Herwijnen and Jamieson, [Fracture Character in Compression Tests](https://arc.lib.montana.edu/snow-science/item/1073),
  International Snow Science Workshop, 2004. The fracture types (SP, SC, RP, PC, BRK) follow its definitions.
- Simenhois and Birkeland, [The Extended Column Test: A Field Test for Fracture Initiation and Propagation](https://arc.lib.montana.edu/snow-science/item/506),
  International Snow Science Workshop, 2006.
- Ross and Jamieson, [The propagation saw test: slope-scale validation and alternative test methods](https://www.cambridge.org/core/journals/journal-of-glaciology/article/propagation-saw-test-slope-scale-validation-and-alternative-test-methods/A2B6261AC3952557B18B284A5435CAC3),
  Journal of Glaciology.
- Jamieson and Johnston, [Rutschblock precision, technique variations and limitations](https://www.cambridge.org/core/journals/journal-of-glaciology/article/rutschblock-precision-technique-variations-and-limitations/F3B44E4485918BB2301E5476331147AB),
  Journal of Glaciology.
- Schweizer and Jamieson, [Snowpack tests for assessing snow-slope instability](https://www.cambridge.org/core/journals/annals-of-glaciology/article/snowpack-tests-for-assessing-snowslope-instability/D9F4E1C8D8EFC93022F76CAF1DFD6930),
  Annals of Glaciology, 2010. The limits of the pole probe, hand shear and shovel shear come from it.
- McCammon and Schweizer, [A field method for identifying structural weaknesses in the snowpack](https://arc.lib.montana.edu/snow-science/objects/issw-2002-477-481.pdf),
  International Snow Science Workshop, 2002. The five warning signs and their thresholds come from it.
- Fierz and others, [The International Classification for Seasonal Snow on the Ground](https://cryosphericsciences.org/publications/snow-classification/),
  UNESCO-IHP Technical Documents in Hydrology No. 83, 2009. The grain type codes and the hand hardness scale follow it.
- Kling, [Making Sense of Snow Stability Tests and How they Fit into Tour Planning](https://backcountryaccess.com/blog/p/making-sense-of-snow-stability-tests),
  Backcountry Access, 2020. The shovel tilt steps follow it.
- Avalanche.org Avalanche Encyclopedia, [Deep Tap Test](https://avalanche.org/avalanche-encyclopedia/snowpack/snowpack-observations/snowpack-test/deep-tap-test-dtt/),
  [Rutschblock Test](https://avalanche.org/avalanche-encyclopedia/snowpack/snowpack-observations/snowpack-test/rutschblock-test-rb/)
  and [Hand pit](https://avalanche.org/avalanche-encyclopedia/snowpack/snowpack-observations/snow-pit/hand-pit/).

## Disclaimer

This is a learning aid, not avalanche training. A single pit is one data point on one
slope. Take an avalanche course, read your local forecast, and never use a test result as
permission to ski a slope.

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md), and add a
line under `Unreleased` in [CHANGELOG.md](CHANGELOG.md) with any change.

## License

MIT. See [LICENSE](LICENSE).
