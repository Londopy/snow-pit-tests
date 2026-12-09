# Changelog

All notable changes to Snow Pit Tests are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/spec/v2.0.0.html). The section for a version is
what appears on its GitHub release page. Validated in CI by
[patchnotes](https://github.com/Londopy/patchnotes).

## [Unreleased]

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

[Unreleased]: https://github.com/Londopy/snow-pit-tests/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/Londopy/snow-pit-tests/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/Londopy/snow-pit-tests/releases/tag/v0.1.0
