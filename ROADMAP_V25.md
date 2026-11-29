# Anime Clicker — Roadmap to v25

## Repository audit (2026-11-29)
- Default branch: `main`, latest main commit `e0452406`; repo remains public and writable through the connected GitHub account.
- The cumulative candidate branch `v24-progress-missions` is 28 commits ahead of main before this v25 increment. It contains the v21/v22 ZIP source archives, v23 save normalization, v24 progress/mission patch, and Android build workflow.
- Open PRs #1 and #2 overlap with cumulative PR #3. PR #3 is still draft and is the preferred cumulative review; none has been merged.
- No open Issues were found in the repository.
- Source code is stored in ZIP archives. Gameplay changes are therefore applied as checked, fail-closed build-time patches; the original ZIPs are preserved.

## v23 — Save-state stability
- [x] Normalize numeric save fields and sanitize malformed collections.
- [x] Four Node regression tests: numeric strings, malformed values, passive currency, upgrade purchase/UI refresh.
- [x] v23 debug APK checksum was verified in the previous run: `079f3eddfc1803214695dabd4ea4294696595a9d236062aefcb8934a07acb0f4`.
- [ ] Install/playtest on a real Android device.

## v24 — Progress and mission-panel usability
- [x] Level-one progress starts at zero earned; progress uses the current level span and caps at 100%.
- [x] Guard against zero/negative progress spans and display full progress at max level.
- [x] Keep mission header visible while mission cards scroll in their panel.
- [x] Fix hero avatar CSS drop-shadow fallback.
- [x] Fail-closed, idempotent patch; six regression/integration checks.
- [x] GitHub Actions Android debug build completed successfully on 2026-11-28 (run #33, commit `6f1243be`). Artifact: 4,280,502 bytes. APK SHA-256: `0615610ebeecb4916bd249970827ae8505d74be709662d92964cce84f73d4c7c`.
- [ ] Real-device install and playtest.

## v25 — Sound UX and release candidate
- [x] Add a persistent 0–100% audio-volume slider beside the existing sound toggle.
- [x] Apply slider level to synthesized sound effects and background melody without changing pitch/timing.
- [x] Default old saves to 70%; clamp malformed and out-of-range volume values.
- [x] Add fail-closed/idempotent patch and regression tests for control markup, save migration, gain scaling, persistence, and real-game JS syntax.
- [ ] Verify the v25 APK build in GitHub Actions and download/verify the artifact.
- [ ] Install and smoke-test on a real Android device (not available remotely).

## Remaining gameplay/release work (requires device playtest and source-art access)
- [ ] Replace weak/placeholder enemy and boss art; keep heroes visually distinct from enemies.
- [ ] Add boss phases/skills and stronger combat feedback.
- [ ] Tune upgrade costs, passive income, boss HP, and progression pace using real playtest data.
- [ ] Check phone/tablet safe areas, touch targets, performance, save migration, reset, and offline progress.
- [ ] Prepare a release candidate; do not publish or merge without user approval.

## Build pipeline
- [x] Select v17/v19/v20/v21/v22 source ZIPs, validate ZIP/project structure, run optional npm tests, emit build info and SHA-256.
- [x] Apply v23 and v24 patches/tests only to the v22 source archive.
- [x] v24 APK built and artifact integrity/checksum independently verified.
- [ ] Improve manual workflow dispatch from `main`: v21/v22 ZIPs and patch scripts are not on main, so the current workflow may fail if those options are selected there. Add pinned fallback-source/script downloads, version-aware build labels/application suffixes, and run a CI build.
