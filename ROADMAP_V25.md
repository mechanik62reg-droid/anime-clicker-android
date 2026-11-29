# Anime Clicker — Roadmap to v25

## Repository audit (2026-11-29)
- Default branch: `main`, latest main commit `e0452406`; repository is public and writable through the connected GitHub account.
- Cumulative candidate branch `v24-progress-missions` is 32 commits ahead of main. It includes v21/v22 ZIP archives, v23 save normalization, v24 progress/mission fixes, v25 volume UI, and workflow reliability changes.
- PR #3 is the single preferred cumulative draft; PRs #1/#2 overlap and should not be merged alongside it. Nothing has been merged.
- No open Issues were found.
- Gameplay sources remain archived in ZIPs; original ZIPs were preserved. Patches are applied during CI builds.

## v23 — Save-state stability
- [x] Normalize saved numeric fields and sanitize malformed collections.
- [x] 4 Node regression tests cover numeric-string saves, malformed values, passive currency, and upgrade purchase/UI refresh.
- [x] v23 debug APK checksum verified in prior run: `079f3eddfc1803214695dabd4ea4294696595a9d236062aefcb8934a07acb0f4`.
- [ ] Real Android install/playtest.

## v24 — Progress and mission-panel usability
- [x] Level-one progress starts at zero; current-level span calculation, zero-span guard, capped progress.
- [x] Mission heading stays visible while cards scroll within their panel.
- [x] Fix avatar CSS filter fallback.
- [x] Fail-closed/idempotent patch; six regression/integration checks.
- [x] Actions build #33 succeeded on 2026-11-28; APK integrity and checksum verified. SHA-256: `0615610ebeecb4916bd249970827ae8505d74be709662d92964cce84f73d4c7c`.
- [ ] Real Android install/playtest.

## v25 — Adjustable audio and candidate build
- [x] Add persistent 0–100% volume slider beside sound toggle.
- [x] Scale synthesized sound effects/background melody gain; preserve pitch/duration.
- [x] Old/malformed save volume defaults to 70%; values are clamped.
- [x] Fail-closed/idempotent patch plus 7 Python tests (UI, normalization, gain, persistence, idempotence, unknown-source rejection, real game JS syntax).
- [x] GitHub Actions run #37 succeeded for commit `2e470cf49f0b390c39a79ef8c7064bbf14a2b050`. v23/v24/v25 patch/test steps, Android project sync, Gradle APK build, metadata/checksum and artifact upload all passed.
- [x] Downloaded and independently checked APK and artifact ZIP. APK size 4,280,958 bytes; SHA-256 `f5fa5a59eb1fe7aa4be472bd8a6aeee02c4c01cf9106e660b959279abe302644`. Extracted HTML contains the volume control and gain patch.
- [ ] Install and smoke-test on a real Android device (not available remotely).

## Remaining gameplay/release work (requires playtest/source-art access)
- [ ] Replace weak/placeholder enemy and boss art; keep hero silhouettes distinct.
- [ ] Add boss phases/skills and stronger combat feedback.
- [ ] Tune upgrade costs, passive income, boss HP and progression pacing from device playtest.
- [ ] Check phone/tablet safe areas, touch targets, performance, save migration/reset/offline progress.
- [ ] Prepare a release candidate; no public release or merge without user approval.

## Build pipeline
- [x] Manual v17/v19/v20/v21/v22 source selection, ZIP/project validation, optional npm tests, build info and SHA-256.
- [x] v23/v24/v25 build-time patches and regression suites run for v22 source.
- [x] Version-aware app ID suffix/build labels; v25 APK installs as a separate app ID from prior versions.
- [x] Pinned fallback source/scripts added for manual builds started from `main`, where v21/v22 ZIPs and patch files are absent.
- [ ] Manual workflow dispatch on `main` with fallback has not yet been exercised; current successful CI was a push build on the candidate branch.
