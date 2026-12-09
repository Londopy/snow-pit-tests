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
written down, and says which question it answers. Each column test also takes an example
result apart piece by piece and lists which results are warning signs; the scene marks a
warning result when it plays one, and so does the result builder. A table sets all the tests side by side. The hand hardness tab draws the example snowpack's profile to scale and
checks each layer boundary for five structural warning signs.

Below the tests, "From the forecast to the pit" takes each avalanche problem a forecast
can name (storm slab, wind slab, persistent slab, deep persistent slab, wet slab) and
shows an example profile, the tests that have something to say about it, and what a pit
cannot settle. Then comes a record for a real pit of your own, a glossary and the list of
sources.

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

- **From the forecast to the pit** has a button for each avalanche problem. The tests it
  lists are links that open that test at the top of the page.
- **Your pit** holds the place, date, aspect, elevation, slope angle, sky, wind and notes
  for a real pit, and a checklist of the six obvious signs of unstable snow. On a phone,
  "Measure the slope with this phone" reads the tilt sensor: hold the long edge of the
  phone along a ski pole lying down the slope.
- **Write down your own result** turns what you saw in a real pit into the field-book
  line, such as `CTM14 (SP) down 45`, and says what it means. Add to log keeps it, with an
  optional note.
- **Pit log** lists the results you have added, to copy or print.
- **Draw your own profile** takes each layer's depth, hand hardness, and optionally its
  grain type and size. It draws the hardness profile, counts the warning signs at each
  boundary between layers, and marks each logged result at its depth.
- **Temperature profile** takes the snow temperature at each depth and works out the
  gradient between readings. More than 1 °C over 10 cm is flagged as strong enough to
  grow facets.

Words with a dotted underline in the notes are glossary terms. Press one to read what it
means.

Print the pit puts all of it on a sheet of its own. A typical pit fits on one page, and
a long one runs on to a second. Everything you enter is saved in your browser,
on your device, and nothing is sent anywhere.

### Pit files

Save as a file downloads the pit as a `.londopy` file, and Open a file loads one back,
on this device or another. The file is a zip archive holding two small text files in
[TOML](https://toml.io/): `londopy.toml`, which says the file is a pit from this page,
and `pit.toml`, which holds the details, signs, layers, temperatures and results. Any
unzip tool and text editor can read it.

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

The tests in `tests/` drive the page in a real browser with
[Playwright](https://playwright.dev/python/) and [pytest](https://pytest.org/):

```
pip install -r tests/requirements.txt
python -m playwright install chromium
python -m pytest tests
```

They also run on every pull request.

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

The page writes its version into every pit file it saves. That is `VERSION` near the top
of the script in `index.html`, and it changes with each release.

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
- Avalanche.org Avalanche Encyclopedia, [Snowpack Test](https://avalanche.org/avalanche-encyclopedia/snowpack/snowpack-observations/snowpack-test/),
  [Extended Column Test](https://avalanche.org/avalanche-encyclopedia/snowpack/snowpack-observations/snowpack-test/extended-column-test-ect/),
  [Compression Test](https://avalanche.org/avalanche-encyclopedia/snowpack/snowpack-observations/snowpack-test/compression-test-ct/),
  [Propagation Saw Test](https://avalanche.org/avalanche-encyclopedia/snowpack/snowpack-observations/snowpack-test/propagation-saw-test-pst/)
  and [Shear Quality / Fracture Character](https://avalanche.org/avalanche-encyclopedia/snowpack/snowpack-observations/snowpack-test/shear-quality-fracture-character/).
  Which results count as warning signs follows them.
- Statham and others, [A conceptual model of avalanche hazard](https://link.springer.com/article/10.1007/s11069-017-3070-5),
  Natural Hazards 90, 2018. The avalanche problem types, and the weak layer and slab each one usually has, come from its table 4.
- Avalanche.org Avalanche Encyclopedia, [Storm Slab](https://avalanche.org/avalanche-encyclopedia/avalanche/avalanche-problem/storm-slab/),
  [Wind Slab](https://avalanche.org/avalanche-encyclopedia/avalanche/avalanche-problem/wind-slab/),
  [Persistent Slab](https://avalanche.org/avalanche-encyclopedia/avalanche/avalanche-problem/persistent-slab/),
  [Deep Persistent Slab](https://avalanche.org/avalanche-encyclopedia/avalanche/avalanche-problem/deep-persistent-slab/),
  [Wet Slab](https://avalanche.org/avalanche-encyclopedia/avalanche/avalanche-problem/wet-slab/),
  [Signs of Instability](https://avalanche.org/avalanche-encyclopedia/snowpack/snowpack-observations/signs-of-instability-red-flags/),
  [Slope Angle](https://avalanche.org/avalanche-encyclopedia/terrain/slope-characteristics/slope-angle/)
  and [Temperature gradient](https://avalanche.org/avalanche-encyclopedia/snowpack/snow-metamorphism/temperature-gradient/).
  The checklist of obvious signs and the 30 to 50 degree band on the slope meter follow them.
- University of British Columbia, ATSC 113, [Rounding and Faceting Snow Crystals](https://www.eoas.ubc.ca/courses/atsc113/snow/met_concepts/07-met_concepts/07de-rounding-faceting-snow-crystals/).
  The 1 °C per 10 cm rule of thumb for a strong temperature gradient comes from it.

## Disclaimer

This is a learning aid, not avalanche training. A single pit is one data point on one
slope. Take an avalanche course, read your local forecast, and never use a test result as
permission to ski a slope.

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md), and add a
line under `Unreleased` in [CHANGELOG.md](CHANGELOG.md) with any change.

## License

MIT. See [LICENSE](LICENSE).
