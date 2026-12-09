# Changelog

All notable changes to Snow Pit Tests are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/spec/v2.0.0.html). Validated in CI by
[patchnotes](https://github.com/Londopy/patchnotes).

## [Unreleased]

## [0.7.1] - 2026-12-09

### Fixed

- The field card fits on one Letter page again. The warning-sign lines added in 0.7.0
  pushed it onto a second page on some systems.

## [0.7.0] - 2026-12-09

### Added

- "Which test answers what": a table of every test, the question it answers, how deep it
  reaches and what it takes. Each test's notes now start with why you would do it.
- A "Reading a result" card for each column test that takes an example code such as
  ECTP12 apart and lists which results are warning signs. Warning results are marked at
  the end of the scene and in the result builder, and the field card lists them.
- A slope picture for loose snow, cornices and glide in "From the forecast to the pit".

### Fixed

- The second press on "Start a new pit" and the Clear buttons counts even when the page
  was busy at the moment you pressed.

## [0.6.0] - 2026-12-08

### Added

- "From the forecast to the pit": pick the avalanche problem in your forecast (storm
  slab, wind slab, persistent slab, deep persistent slab, wet slab) to see an example
  profile, the tests that have something to say about it, and what a pit cannot settle.
  Links to forecasts for the United States, Canada and Europe.
- A record for your own pit: place, date, aspect, elevation, slope angle, sky, wind and
  notes, with a checklist of the six obvious signs of unstable snow.
- A slope angle meter that reads a phone's tilt sensor and marks the 30 to 50 degree band
  where most slab avalanches start.
- A temperature profile that works out the gradient between readings and flags the ones
  strong enough to grow facets.
- Save a pit as a `.londopy` file and open it again, on any device.
- Logged results that have a depth are marked on your profile at that depth.
- Glossary terms in the notes open their entry when pressed.
- Browser tests, run on every pull request.

### Changed

- Printing the pit now gives the whole record: details, obvious signs, the profile with
  its results, temperatures and the log. A typical pit fits on one page.

## [0.5.0] - 2026-12-08

### Added

- The shovel shear and shovel tilt tests.
- Animations for the pole probe and for the hand pit with a hand shear.
- "Draw your own profile": enter each layer's depth, hand hardness, grain type and grain
  size, and get the hardness profile drawn.
- A count of five structural warning signs at every boundary between layers, for your own
  profile and for the example snowpack.
- A pit log that keeps the results you write down, with notes, to copy or print.
- A "Read the code" quiz that shows a recorded line and asks what happened, and an option
  to hide the captions while a question is open.
- "Steps as text" under the timeline: the steps of the current test as a list of buttons.
- Notes on where to dig a pit.
- A web app manifest and icons, so a phone can add the page to its home screen.

### Changed

- The Rutschblock is shown on a slope of about 30 degrees, with the skier standing
  upright on it.
- The quick checks moved from a section below the tests to a tab of their own.
- The hardness scale on the profile now runs to ice.

## [0.4.0] - 2026-12-08

### Added

- A section on quick checks that need no pit: the pole probe, the hand pit and the hand
  shear, with what each one misses.

## [0.3.0] - 2026-12-08

### Added

- The deep tap test, with sudden collapse, resistant planar and no-fracture outcomes.
- The Rutschblock, with a skier loading the block and releases on the second, fourth or
  sixth loading step, or none.
- A quiz that plays a random test without showing how it is recorded and asks you to pick
  the line you would write down. `#quiz` opens it directly.
- "Write down your own result", which turns what you saw into the field-book line and
  says what it means.
- A switch between centimetres and inches for the dimensions.
- A button to copy a link to the current test and result.
- A one-page field card to print.
- A glossary and a list of sources.
- Offline use: once the page has loaded it keeps working without a connection.

### Changed

- three.js and the fonts are served from the repository, so the page makes no requests to
  other sites.
- The hardness profile on the hand hardness tab is drawn to scale, with a depth axis.
- The weak-layer label is darker in light mode, so it is easier to read.

## [0.2.0] - 2026-12-08

### Added

- Five compression test outcomes to pick from: sudden planar, sudden collapse, resistant
  planar, progressive compression and no fracture, with a note on what each one means.
- Step marks on the timeline, previous and next step buttons, a step counter and a
  playback speed button.
- Zoom, by buttons, pinch or keyboard, and a button to reset the view.
- Keyboard shortcuts: Space to play or pause, Left and Right to move between steps, and
  arrow keys on the test tabs and the 3D view.
- Links that open a given test and result, such as `#ect-n`.
- A footer with links to the disclaimer, the source, the issue tracker and the license.
- A disclaimer panel.
- A favicon and a preview image for shared links.

### Changed

- The tapping hand is now a jointed arm that moves from the wrist, the elbow or the
  shoulder, to match the stage of the test.
- Tools and snow cast shadows, the fracture visibly runs along the weak layer, and the
  block dips with each tap.
- The view eases between tests instead of jumping.
- The body text is set in IBM Plex Sans.

### Fixed

- The tapping hand no longer jumps at the change of stage or after the last tap.
- The controls are hidden when the 3D view cannot load, instead of doing nothing.

## [0.1.0] - 2026-12-08

### Added

- Step-by-step 3D walkthroughs of digging the pit, the hand hardness profile, the
  compression test, the extended column test and the propagation saw test.
- Selectable outcomes for the extended column test (ECTP, ECTN, ECTX, ECTPV) and the
  propagation saw test (END, ARR, SF).
- Notes for each test on how to build it, how to record the result and what it tells you.

[Unreleased]: https://github.com/Londopy/snow-pit-tests/compare/v0.7.1...HEAD
[0.7.1]: https://github.com/Londopy/snow-pit-tests/compare/v0.7.0...v0.7.1
[0.7.0]: https://github.com/Londopy/snow-pit-tests/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/Londopy/snow-pit-tests/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/Londopy/snow-pit-tests/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/Londopy/snow-pit-tests/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/Londopy/snow-pit-tests/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/Londopy/snow-pit-tests/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/Londopy/snow-pit-tests/releases/tag/v0.1.0
